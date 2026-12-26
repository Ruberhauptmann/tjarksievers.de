#!/usr/bin/env python3
"""Publish allowlisted lecture notes and Obsidian notes into one Hugo section."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import tomllib
import unicodedata
from collections import deque
from dataclasses import dataclass
from datetime import date, datetime, timezone
from functools import lru_cache
from pathlib import Path
from typing import Sequence
from urllib.parse import quote


SITE_DIR = Path(__file__).resolve().parents[1]
PRESERVED_OUTPUT_FILES = {"_index.md", ".gitignore"}
OBSIDIAN_LINK = re.compile(r"(!?)\[\[([^\]]+)\]\]")
IMAGE_SUFFIXES = {".gif", ".jpeg", ".jpg", ".png", ".svg", ".webp"}
HEADING = re.compile(r"^(#{1,6})\s")
FLASHCARD_HEADING = re.compile(r"^(#{1,6})\s+(?:flashcards|lernkarten)\s*$", re.IGNORECASE)
HORIZONTAL_RULE = {"---", "***", "___"}


class PublishError(Exception):
    """Raised when curation or source content is unsafe or incomplete."""


@dataclass
class PlannedNote:
    destination: str
    files: list[tuple[Path, str]]
    index_content: str | None = None


def _validate_filename(value: str, description: str) -> None:
    path = Path(value)
    if (
        not value
        or value.startswith(".")
        or value in {".", ".."}
        or path.is_absolute()
        or path.name != value
        or "/" in value
        or "\\" in value
    ):
        raise PublishError(f"{description} must be a plain file or folder name: {value!r}")


def _validate_vault_relative(value: str, description: str) -> None:
    path = Path(value)
    if not value or path.is_absolute() or ".." in path.parts:
        raise PublishError(f"{description} must be a safe vault-relative path: {value!r}")


def _read_config(path: Path) -> dict:
    try:
        with path.open("rb") as manifest_file:
            config = tomllib.load(manifest_file)
    except (OSError, tomllib.TOMLDecodeError) as error:
        raise PublishError(f"Could not read curation manifest {path}: {error}") from error

    notes = config.get("notes", [])
    if not isinstance(notes, list) or not all(isinstance(note, str) for note in notes):
        raise PublishError("Curation manifest must contain a notes array of folder names")
    if len(notes) != len(set(notes)):
        raise PublishError("Curation manifest contains duplicate note entries")
    for note in notes:
        _validate_filename(note, "Note entry")
    for key in ("obsidian_vault", "obsidian_toc", "reference_folder", "reference_category", "reference_type"):
        if key in config and not isinstance(config[key], str):
            raise PublishError(f"{key} in the curation manifest must be a string")
    if "obsidian_toc" in config:
        _validate_vault_relative(config["obsidian_toc"], "Obsidian TOC")
    if "reference_folder" in config:
        if not config["reference_folder"].strip():
            raise PublishError("reference_folder in the curation manifest must be a non-empty string")
        _validate_filename(config["reference_folder"], "reference_folder")
    if "reference_category" in config and not config["reference_category"].strip():
        raise PublishError("reference_category in the curation manifest must be a non-empty string")
    return config


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        raise PublishError(f"Could not read {path}: {error}") from error


def _split_inline_list(value: str) -> list[str]:
    parts = []
    start = 0
    quote_char = None
    for index, char in enumerate(value):
        if quote_char:
            if char == quote_char:
                quote_char = None
        elif char in {'"', "'"}:
            quote_char = char
        elif char == ",":
            parts.append(value[start:index])
            start = index + 1
    parts.append(value[start:])
    return parts


def _parse_yaml_scalar(value: str):
    value = value.strip()
    if not value:
        return None
    if value.startswith('"') and value.endswith('"'):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value[1:-1]
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1].replace("''", "'")
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        return [] if not inner else [_parse_yaml_scalar(part) for part in _split_inline_list(inner)]
    lowered = value.lower()
    if lowered == "true":
        return True
    if lowered == "false":
        return False
    if lowered in {"null", "~"}:
        return None
    return value


_BLOCK_SCALAR = re.compile(r"^([>|])([+-]?\d?|\d?[+-]?)$")


def _parse_block_scalar(lines: list[str], start: int, style: str, chomping: str) -> tuple[str, int]:
    """Collect an indented YAML block scalar; return (text, index of the next unconsumed line)."""
    collected = []
    index = start
    while index < len(lines):
        line = lines[index]
        if line.strip() and not line[:1].isspace():
            break
        collected.append(line)
        index += 1
    indent = None
    for line in collected:
        if line.strip():
            indent = len(line) - len(line.lstrip())
            break
    content = []
    for line in collected:
        if not line.strip():
            content.append("")
        elif indent is not None and len(line) >= indent:
            content.append(line[indent:])
        else:
            content.append(line.lstrip())
    if style == "|":
        text = "\n".join(content)
    else:
        # Folded style: a newline between two non-empty lines becomes a space,
        # a blank line becomes a newline.
        text = ""
        previous_nonempty = False
        for line in content:
            if line == "":
                text += "\n"
                previous_nonempty = False
            else:
                if previous_nonempty:
                    text += " "
                text += line
                previous_nonempty = True
    if chomping == "-":
        text = text.rstrip("\n")
    elif chomping != "+" and text.strip():
        text = text.rstrip("\n") + "\n"
    return text, index


def _parse_simple_yaml(text: str) -> dict:
    """Parse the top-level YAML fields used by Obsidian/Zotero notes.

    This intentionally handles scalar fields, block scalars, and simple lists
    without requiring a third-party YAML package. Hugo remains responsible for
    rendering the body.
    """
    result = {}
    current_key = None
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        raw_line = lines[index]
        index += 1
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        if raw_line[:1].isspace():
            stripped = raw_line.strip()
            if current_key and stripped.startswith("- "):
                if not isinstance(result.get(current_key), list):
                    result[current_key] = []
                result[current_key].append(_parse_yaml_scalar(stripped[2:]))
            continue
        match = re.match(r"^([^:]+):[ \t]*(.*)$", raw_line)
        if not match:
            continue
        key = match.group(1).strip()
        value = match.group(2).strip()
        block = _BLOCK_SCALAR.match(value)
        if block:
            indicators = block.group(2)
            chomping = next((char for char in indicators if char in "+-"), "")
            result[key], index = _parse_block_scalar(lines, index, block.group(1), chomping)
        else:
            result[key] = _parse_yaml_scalar(value) if value else None
        current_key = key
    return result


def _split_note(path: Path) -> tuple[dict, str]:
    text = _read_text(path)
    if text.startswith("+++"):
        parts = text.split("+++", 2)
        if len(parts) != 3 or parts[0].strip():
            raise PublishError(f"Note {path} does not have valid TOML frontmatter")
        try:
            return tomllib.loads(parts[1]), parts[2]
        except tomllib.TOMLDecodeError as error:
            raise PublishError(f"Could not parse frontmatter in {path}: {error}") from error
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) != 3 or parts[0].strip():
            raise PublishError(f"Note {path} does not have valid YAML frontmatter")
        return _parse_simple_yaml(parts[1]), parts[2]
    return {}, text


def _metadata_value(metadata: dict, key: str):
    for candidate, value in metadata.items():
        if candidate.lower() == key.lower():
            return value
    return None


def _metadata_list(value) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item) for item in value if item is not None and str(item).strip()]
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []


def _note_title(metadata: dict, path: Path, fallback: str) -> str:
    title = _metadata_value(metadata, "title")
    if isinstance(title, str) and title.strip():
        return title.strip()
    return fallback or path.stem


def _note_date(metadata: dict, path: Path | None = None) -> date | None:
    for key in ("date_finished", "date", "published", "created", "lastmod", "modified"):
        value = _metadata_value(metadata, key)
        if isinstance(value, datetime):
            return value.date()
        if isinstance(value, date):
            return value
        if isinstance(value, str):
            match = re.match(r"^(\d{4}[-/]\d{2}[-/]\d{2})", value.strip())
            if match:
                try:
                    return date.fromisoformat(match.group(1).replace("/", "-"))
                except ValueError:
                    pass
    if path is not None:
        try:
            return datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).date()
        except OSError as error:
            raise PublishError(f"Could not read modification date for {path}: {error}") from error
    return None


def _toml_value(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, (list, tuple)):
        return "[" + ", ".join(_toml_value(item) for item in value) + "]"
    if isinstance(value, dict):
        return "{" + ", ".join(f"{key} = {_toml_value(item)}" for key, item in value.items()) + "}"
    if isinstance(value, (int, float)):
        return str(value)
    if value is None:
        return '""'
    return json.dumps(str(value), ensure_ascii=False)


def _frontmatter(fields: dict) -> str:
    lines = ["+++"]
    for key, value in fields.items():
        if value is None or value == []:
            continue
        lines.append(f"{key} = {_toml_value(value)}")
    lines.append("+++")
    return "\n".join(lines) + "\n"


def _slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_value).strip("-").lower()
    return slug or "note"


def _check_separate_directories(source: Path, output: Path) -> None:
    source_resolved = source.resolve()
    output_resolved = output.resolve()
    if (
        source_resolved == output_resolved
        or source_resolved in output_resolved.parents
        or output_resolved in source_resolved.parents
    ):
        raise PublishError("Source and output directories must be separate and must not be nested")


def _clear_generated_output(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    for child in output.iterdir():
        if child.name in PRESERVED_OUTPUT_FILES:
            continue
        if child.is_symlink() or not child.is_dir():
            child.unlink()
        else:
            shutil.rmtree(child)


def _plan_lecture_notes(source: Path, notes: Sequence[str]) -> list[PlannedNote]:
    plan = []
    for note in notes:
        note_dir = source / note
        index = note_dir / "index.md"
        if not index.is_file():
            raise PublishError(f"Allowlisted note has no index.md: {index}")
        metadata, _body = _split_note(index)
        files = [(index, "index.md")]
        download = _metadata_value(metadata, "download")
        if download is not None:
            if not isinstance(download, str):
                raise PublishError(f"download in {index} must be a string")
            if download:
                _validate_filename(download, f"PDF declared in {index}")
                if Path(download).suffix.lower() != ".pdf":
                    raise PublishError(f"download in {index} must name a PDF file")
                pdf = note_dir / download
                if not pdf.is_file():
                    raise PublishError(f"Allowlisted note declares a missing PDF: {pdf}")
                files.append((pdf, download))
        plan.append(PlannedNote(note, files))
    return plan


def _vault_indexes(vault: Path) -> tuple[dict[str, list[Path]], dict[str, list[Path]]]:
    note_index: dict[str, list[Path]] = {}
    file_index: dict[str, list[Path]] = {}
    for path in vault.rglob("*"):
        if not path.is_file() or path.is_symlink():
            continue
        relative = path.relative_to(vault)
        if any(part in {".obsidian", ".trash"} for part in relative.parts):
            continue
        if path.suffix.lower() == ".md":
            for key in {path.stem, str(relative.with_suffix(""))}:
                if path not in note_index.setdefault(key, []):
                    note_index[key].append(path)
        else:
            for key in {path.name, str(relative)}:
                if path not in file_index.setdefault(key, []):
                    file_index[key].append(path)
    return note_index, file_index


def _one_match(index: dict[str, list[Path]], key: str, description: str) -> Path | None:
    matches = index.get(key, [])
    if len(matches) > 1:
        raise PublishError(f"Ambiguous {description} {key!r}: {len(matches)} matches")
    return matches[0] if matches else None


def _resolve_note(target: str, vault: Path, note_index: dict[str, list[Path]]) -> Path | None:
    target = target.strip()
    if target.endswith(".md"):
        target = target[:-3]
    match = _one_match(note_index, target, "Obsidian note")
    if match:
        return match
    # Obsidian also accepts shortened/path-style links. If the full path does
    # not exist, use a unique basename match rather than guessing between notes.
    basename = target.rsplit("/", 1)[-1]
    if basename != target:
        return _one_match(note_index, basename, "Obsidian note")
    direct = vault / f"{target}.md"
    if direct.is_file() and not direct.is_symlink() and _inside_vault(direct, vault):
        return direct
    return None


def _inside_vault(path: Path, vault: Path) -> bool:
    try:
        relative = path.resolve().relative_to(vault.resolve())
    except ValueError:
        return False
    return not any(part in {".obsidian", ".trash"} for part in relative.parts)


def _resolve_file(target: str, note: Path, vault: Path, file_index: dict[str, list[Path]]) -> Path | None:
    target = target.strip()
    candidates = []
    if "/" in target or "\\" in target:
        candidates.extend([note.parent / target, vault / target])
    else:
        candidates.extend([note.parent / target, vault / "attachments" / target])
    for candidate in candidates:
        if candidate.is_file() and not candidate.is_symlink() and _inside_vault(candidate, vault):
            return candidate
    key = target.replace("\\", "/")
    match = _one_match(file_index, key, "Obsidian attachment")
    if match:
        return match
    if "/" not in key:
        return _one_match(file_index, Path(key).name, "Obsidian attachment")
    return None


def _split_wiki_target(raw: str) -> tuple[str, str, str]:
    target, separator, alias = raw.partition("|")
    target = target.strip()
    alias = alias.strip() if separator else ""
    target, fragment_separator, fragment = target.partition("#")
    return target.strip(), alias, fragment if fragment_separator else ""


def _linked_vault_notes(body: str, vault: Path, note_index: dict[str, list[Path]]) -> list[Path]:
    """Return vault notes referenced by wiki-links outside code fences."""
    linked = []
    fence = None
    for line in body.splitlines(keepends=True):
        fence_match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence_match:
            marker = fence_match.group(1)
            fence = None if fence == marker else (fence or marker)
            continue
        if fence is None:
            for match in OBSIDIAN_LINK.finditer(line):
                target, _alias, _fragment = _split_wiki_target(match.group(2))
                note = _resolve_note(target, vault, note_index)
                if note is not None:
                    linked.append(note)
    return linked


def _read_toc(path: Path) -> list[dict]:
    entries = []
    section = "Notes"
    category = "Notes"
    for line in _read_text(path).splitlines():
        heading = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if heading:
            title = heading.group(2).strip()
            if len(heading.group(1)) == 1:
                section = title
                category = title
            else:
                category = title
            continue
        match = re.match(r"^\s*[-*]\s+\[\[([^\]]+)\]\]", line)
        if not match:
            continue
        target, alias, _fragment = _split_wiki_target(match.group(1))
        if target:
            entries.append({
                "target": target,
                "alias": alias,
                "section": section,
                "category": category,
                "order": len(entries),
            })
    return entries


def _plain_text(value: str) -> str:
    return value.replace("[", "\\[").replace("]", "\\]")


def _arxiv_from_text(value: str) -> str | None:
    match = re.search(
        r"https?://(?:www\.)?arxiv\.org/(?:abs|pdf)/([^\s\)\]>\"']+)",
        value,
        re.IGNORECASE,
    )
    if match:
        identifier = match.group(1).rstrip(".,);")
        return f"https://arxiv.org/abs/{identifier}"
    match = re.search(r"10\.48550/arXiv\.([^\s\"']+)", value, re.IGNORECASE)
    if match:
        return f"https://arxiv.org/abs/{match.group(1).rstrip('.,);')}"
    return None


@lru_cache(maxsize=None)
def _paper_url(path: Path) -> str | None:
    metadata, body = _split_note(path)
    for key in ("arxiv", "arxiv_id", "url", "doi"):
        value = _metadata_value(metadata, key)
        if value is not None:
            arxiv_url = _arxiv_from_text(str(value))
            if arxiv_url:
                return arxiv_url
    arxiv_url = _arxiv_from_text(body)
    if arxiv_url:
        return arxiv_url

    url = _metadata_value(metadata, "url")
    if isinstance(url, str) and url.strip().startswith(("http://", "https://")):
        return url.strip()
    doi = _metadata_value(metadata, "doi")
    if isinstance(doi, str) and doi.strip():
        return f"https://doi.org/{doi.strip()}"
    return None


def _strip_flashcard_sections(body: str) -> str:
    """Remove flashcard sections (spaced-repetition cards) from a note body.

    A section runs from a "Flashcards"/"Lernkarten" heading up to the next
    heading of the same or higher level, including the horizontal rule above
    the heading. Headings inside code fences are left untouched.
    """
    output: list[str] = []
    fence = None
    skip_level = 0
    for line in body.splitlines(keepends=True):
        fence_match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence_match:
            marker = fence_match.group(1)
            if fence is None:
                fence = marker
            elif fence == marker:
                fence = None
        elif fence is None:
            heading = HEADING.match(line)
            if heading is not None:
                level = len(heading.group(1))
                if skip_level:
                    if level <= skip_level:
                        skip_level = 0
                        output.append(line)
                    continue
                if FLASHCARD_HEADING.match(line):
                    skip_level = level
                    while output and not output[-1].strip():
                        output.pop()
                    if output and output[-1].strip() in HORIZONTAL_RULE:
                        output.pop()
                        while output and not output[-1].strip():
                            output.pop()
                    if output:
                        output.append("\n")
                    continue
                output.append(line)
                continue
        if skip_level:
            continue
        output.append(line)
    text = "".join(output)
    if skip_level and text.strip():
        # The flashcard section ran to the end of the note.
        text = text.rstrip("\n") + "\n"
    return text


def _transform_obsidian_body(
    note: Path,
    body: str,
    metadata: dict,
    vault: Path,
    note_index: dict[str, list[Path]],
    file_index: dict[str, list[Path]],
    selected_slugs: dict[Path, str],
    selected_titles: dict[Path, str],
) -> tuple[str, list[tuple[Path, str]], str | None]:
    body = _strip_flashcard_sections(body)
    files: list[tuple[Path, str]] = []
    used_names: dict[str, Path] = {}
    first_pdf = None

    def copy_file(source: Path) -> str:
        nonlocal first_pdf
        name = source.name
        if name in used_names and used_names[name] != source:
            raise PublishError(f"Different attachments named {name!r} in {note}")
        used_names[name] = source
        if all(existing != source for existing, _name in files):
            files.append((source, name))
        if source.suffix.lower() == ".pdf" and first_pdf is None:
            first_pdf = name
        return name

    declared_download = _metadata_value(metadata, "download")
    if isinstance(declared_download, str) and declared_download:
        attachment = _resolve_file(declared_download, note, vault, file_index)
        if attachment is None:
            raise PublishError(f"Declared download not found in {note}: {declared_download}")
        copy_file(attachment)

    def replace(match: re.Match) -> str:
        is_embed = bool(match.group(1))
        target, alias, fragment = _split_wiki_target(match.group(2))
        linked_note = _resolve_note(target, vault, note_index)
        if linked_note is not None:
            resolved = linked_note.resolve()
            slug = selected_slugs.get(resolved)
            label = alias or linked_note.stem
            if slug:
                label = selected_titles.get(resolved, label)
                return f"[{_plain_text(label)}](../{slug}/)"
            return _plain_text(label)

        attachment = _resolve_file(target, note, vault, file_index)
        if attachment is not None:
            name = copy_file(attachment)
            label = alias or attachment.stem
            resource = quote(name)
            if fragment:
                resource += f"#{fragment}"
            if is_embed and attachment.suffix.lower() in IMAGE_SUFFIXES:
                return f"![{_plain_text(label)}](<{resource}>)"
            return f"[{_plain_text(label)}](<{resource}>)"
        return _plain_text(alias or target)

    transformed = []
    fence = None
    for line in body.splitlines(keepends=True):
        fence_match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence_match:
            marker = fence_match.group(1)
            if fence is None:
                fence = marker
            elif fence == marker:
                fence = None
            transformed.append(line)
        elif fence is None:
            transformed.append(OBSIDIAN_LINK.sub(replace, line))
        else:
            transformed.append(line)
    text = re.sub(r"[ \t]+(?=\r?$)", "", "".join(transformed), flags=re.MULTILINE)
    return text, files, first_pdf


def _plan_obsidian_notes(
    vault: Path,
    toc: Path,
    reserved_destinations: set[str],
    reference_folder: str = "Paper",
    reference_category: str = "References",
    reference_type: str = "atomic",
) -> list[PlannedNote]:
    if not toc.is_file():
        raise PublishError(f"Obsidian TOC not found: {toc}")
    note_index, file_index = _vault_indexes(vault)
    entries = _read_toc(toc)
    resources_root = toc.resolve().parent

    def category_name(value: str) -> str:
        """Category name taken from the vault value, first letter capitalized."""
        key = value.strip()
        return key[:1].upper() + key[1:]

    def note_folder(note: Path) -> str | None:
        """Folder of a note inside the resources root (the TOC's directory), if any."""
        try:
            relative = note.resolve().relative_to(resources_root)
        except ValueError:
            return None
        if len(relative.parts) < 2:
            return None
        return relative.parts[0]

    # A note's category comes from its own frontmatter, not from the note that
    # links to it: `type` for papers and textbooks, `area` for topics. Notes
    # without frontmatter fall back to their folder under the resources root,
    # where TOC headings provide the display name for folders that contain
    # TOC-listed notes (e.g. "Software and Programming" -> "Software and
    # Tooling"); other folders use their own name.
    folder_category: dict[str, str] = {}
    for entry in entries:
        source = _resolve_note(entry["target"], vault, note_index)
        if source is None:
            raise PublishError(f"TOC link not found in vault: {entry['target']}")
        folder = note_folder(source)
        if folder is not None and folder != reference_folder:
            folder_category.setdefault(folder, entry["category"])

    def categorize(note: Path, metadata: dict, fallback_category: str) -> tuple[str, bool]:
        """Return (category, hidden) from the note's metadata, then its folder."""
        raw_types = _metadata_list(_metadata_value(metadata, "type"))
        types = [value.lower() for value in raw_types]
        if reference_type in types:
            return reference_category, True
        if "topic" in types:
            area = _metadata_value(metadata, "area")
            if isinstance(area, str) and area.strip():
                return category_name(area), False
        if raw_types:
            return category_name(raw_types[0]), False
        folder = note_folder(note)
        if folder is None:
            return fallback_category, False
        if folder == reference_folder:
            return reference_category, True
        return folder_category.get(folder, folder), False

    # Notes are pulled in transitively: every note linked from a selected note
    # is selected as well, so internal links resolve on the public site.
    # Atomic reference notes (`type: atomic`, or reference_folder for notes
    # without frontmatter) are published like any other note, but hidden from
    # list pages and grouped under reference_category.
    selected: list[tuple[Path, str, str, bool, str]] = []
    seen: set[Path] = set()
    destinations = set(reserved_destinations)
    queue: deque[tuple[Path, str]] = deque()

    def add(source: Path, fallback_category: str, title_fallback: str) -> None:
        resolved = source.resolve()
        if resolved in seen:
            return
        slug = _slugify(source.stem)
        if slug in destinations:
            raise PublishError(f"Duplicate public note destination: {slug}")
        metadata, _body = _split_note(source)
        category, hidden = categorize(source, metadata, fallback_category)
        seen.add(resolved)
        destinations.add(slug)
        selected.append((source, slug, category, hidden, title_fallback))
        queue.append((source, category))

    for entry in entries:
        source = _resolve_note(entry["target"], vault, note_index)
        if source is None:
            raise PublishError(f"TOC link not found in vault: {entry['target']}")
        add(source, entry["category"], entry["alias"] or entry["target"])

    while queue:
        source, category = queue.popleft()
        _metadata, body = _split_note(source)
        for linked in _linked_vault_notes(body, vault, note_index):
            add(linked, category, linked.stem)

    selected_slugs = {source.resolve(): slug for source, slug, _category, _hidden, _fallback in selected}
    selected_titles = {}
    for source, _slug, _category, _hidden, title_fallback in selected:
        metadata, _body = _split_note(source)
        selected_titles[source.resolve()] = _note_title(metadata, source, title_fallback)
    plan = []
    for source, slug, category, hidden, _fallback in selected:
        metadata, body = _split_note(source)
        body, files, first_pdf = _transform_obsidian_body(
            source, body, metadata, vault, note_index, file_index, selected_slugs, selected_titles
        )
        title = selected_titles[source.resolve()]
        fields = {
            "title": title,
            "url": f"/notes/{slug}/",
            "categories": [category],
        }
        if hidden:
            # Hidden from the notes overview and taxonomy lists, but still
            # rendered so internal links to the reference page resolve.
            fields["build"] = {"list": "never", "render": "always"}
            reference_url = _paper_url(source)
            if reference_url:
                fields["link"] = reference_url
        tags = _metadata_list(_metadata_value(metadata, "tags"))
        if not tags:
            tags = _metadata_list(_metadata_value(metadata, "topics"))
        if tags:
            fields["tags"] = tags
        summary = _metadata_value(metadata, "summary")
        if isinstance(summary, str) and summary.strip():
            fields["summary"] = summary.strip()
        published_date = _note_date(metadata, source)
        if published_date:
            fields["date"] = published_date
            fields["lastmod"] = published_date
        if first_pdf:
            fields["download"] = first_pdf
        plan.append(PlannedNote(slug, files, _frontmatter(fields) + body))
    return plan


def publish(
    manifest: Path,
    source: Path,
    output: Path,
    obsidian_vault: Path | None = None,
    obsidian_toc: Path | None = None,
) -> int:
    """Generate the shared public notes tree and return the number of notes."""
    config = _read_config(manifest)
    _check_separate_directories(source, output)
    plan = _plan_lecture_notes(source, config.get("notes", []))
    destinations = {item.destination for item in plan}

    toc_setting = config.get("obsidian_toc")
    vault_setting = obsidian_vault or config.get("obsidian_vault")
    if toc_setting or obsidian_toc:
        if not vault_setting:
            raise PublishError("An Obsidian TOC requires --obsidian-vault or obsidian_vault in the manifest")
        vault = Path(vault_setting).expanduser()
        if obsidian_toc is not None:
            toc = obsidian_toc if obsidian_toc.is_absolute() else vault / obsidian_toc
        else:
            toc = vault / toc_setting
        _check_separate_directories(vault, output)
        reference_folder = (config.get("reference_folder") or "Paper").strip()
        reference_category = (config.get("reference_category") or "References").strip()
        reference_type = (config.get("reference_type") or "atomic").strip()
        plan.extend(
            _plan_obsidian_notes(
                vault,
                toc,
                destinations,
                reference_folder,
                reference_category,
                reference_type,
            )
        )

    _clear_generated_output(output)
    for item in plan:
        destination = output / item.destination
        destination.mkdir(parents=True, exist_ok=True)
        if item.index_content is not None:
            (destination / "index.md").write_text(item.index_content, encoding="utf-8")
        for source_file, filename in item.files:
            shutil.copy2(source_file, destination / filename)
    return len(plan)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=SITE_DIR / "notes-curation.toml")
    parser.add_argument("--source", type=Path, default=SITE_DIR / "content" / "lecture-notes")
    parser.add_argument("--output", type=Path, default=SITE_DIR / "content" / "notes")
    parser.add_argument("--obsidian-vault", type=Path)
    parser.add_argument("--obsidian-toc", type=Path)
    args = parser.parse_args(argv)

    try:
        count = publish(
            args.manifest,
            args.source,
            args.output,
            obsidian_vault=args.obsidian_vault,
            obsidian_toc=args.obsidian_toc,
        )
    except PublishError as error:
        parser.exit(1, f"error: {error}\n")
    print(f"Published {count} public note(s) to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
