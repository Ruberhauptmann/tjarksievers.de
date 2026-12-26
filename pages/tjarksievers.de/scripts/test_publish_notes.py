import json
import os
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from publish_notes import PublishError, _parse_simple_yaml, publish


class PublishNotesTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.source = self.root / "lecture-notes"
        self.output = self.root / "notes"
        self.manifest = self.root / "notes-curation.toml"
        self.source.mkdir()
        self.output.mkdir()
        (self.output / "_index.md").write_text("section", encoding="utf-8")
        (self.output / ".gitignore").write_text("generated", encoding="utf-8")

    def tearDown(self):
        self.temp_dir.cleanup()

    def add_note(self, name, *, pdf=True, tex=True):
        note_dir = self.source / name
        note_dir.mkdir()
        (note_dir / "index.md").write_text(
            '+++\ntitle = "Test note"\ndownload = "classnotes.pdf"\ncategories = ["Lecture Notes"]\n+++\n\nSummary\n',
            encoding="utf-8",
        )
        if pdf:
            (note_dir / "classnotes.pdf").write_bytes(b"pdf")
        if tex:
            (note_dir / "classnotes.tex").write_text("private source", encoding="utf-8")
        chapters = note_dir / "chapters"
        chapters.mkdir()
        (chapters / "secret.pdf").write_bytes(b"private chapter")

    def set_notes(self, notes):
        entries = ", ".join(json.dumps(note) for note in notes)
        self.manifest.write_text(f"notes = [{entries}]\n", encoding="utf-8")

    def test_copies_only_allowlisted_page_and_declared_pdf(self):
        self.add_note("Public note")
        self.add_note("Private note")
        (self.output / "stale").mkdir()
        (self.output / "stale" / "old.md").write_text("old", encoding="utf-8")
        self.set_notes(["Public note"])

        self.assertEqual(publish(self.manifest, self.source, self.output), 1)

        published = self.output / "Public note"
        self.assertTrue((published / "index.md").is_file())
        self.assertIn('categories = ["Lecture Notes"]', (published / "index.md").read_text(encoding="utf-8"))
        self.assertTrue((published / "classnotes.pdf").is_file())
        self.assertFalse((published / "classnotes.tex").exists())
        self.assertFalse((published / "chapters").exists())
        self.assertFalse((self.output / "Private note").exists())
        self.assertFalse((self.output / "stale").exists())
        self.assertEqual((self.output / "_index.md").read_text(encoding="utf-8"), "section")
        self.assertEqual((self.output / ".gitignore").read_text(encoding="utf-8"), "generated")

    def test_empty_allowlist_removes_generated_notes(self):
        self.add_note("Private note")
        (self.output / "old-note").mkdir()
        self.set_notes([])

        self.assertEqual(publish(self.manifest, self.source, self.output), 0)

        self.assertFalse((self.output / "old-note").exists())
        self.assertFalse((self.output / "Private note").exists())
        self.assertTrue((self.output / "_index.md").is_file())

    def test_missing_pdf_fails_before_clearing_output(self):
        self.add_note("Incomplete note", pdf=False)
        (self.output / "keep-on-error").write_text("keep", encoding="utf-8")
        self.set_notes(["Incomplete note"])

        with self.assertRaises(PublishError):
            publish(self.manifest, self.source, self.output)

        self.assertTrue((self.output / "keep-on-error").is_file())

    def test_rejects_path_traversal(self):
        self.set_notes(["../private"])

        with self.assertRaises(PublishError):
            publish(self.manifest, self.source, self.output)

    def set_obsidian(self, vault, toc="03 Resources/Overview over my notes.md"):
        self.manifest.write_text(
            f"obsidian_vault = {json.dumps(str(vault))}\n"
            f"obsidian_toc = {json.dumps(toc)}\n",
            encoding="utf-8",
        )

    def test_imports_toc_notes_links_and_attachments(self):
        vault = self.root / "vault"
        resources = vault / "03 Resources"
        science = resources / "Science Topics"
        attachments = science / "attachments"
        science.mkdir(parents=True)
        attachments.mkdir()
        (resources / "Overview over my notes.md").write_text(
            "# Scientific Topics\n## General\n- [[Topic]]\n- [[Other|Other alias]]\n",
            encoding="utf-8",
        )
        topic_path = science / "Topic.md"
        topic_path.write_text(
            "---\nTitle: \"Topic title\"\n---\n"
            "See [[Other]] and [[Private]] and ![[image.png|diagram]] and ![[slides.pdf#page=2]].\n",
            encoding="utf-8",
        )
        modified = datetime(2024, 1, 1, tzinfo=timezone.utc).timestamp()
        os.utime(topic_path, (modified, modified))
        (science / "Other.md").write_text("Intro\n# Wrong title\n", encoding="utf-8")
        (science / "Private.md").write_text("Private body\n", encoding="utf-8")
        (attachments / "image.png").write_bytes(b"image")
        (attachments / "slides.pdf").write_bytes(b"pdf")
        self.set_obsidian(vault)

        self.assertEqual(publish(self.manifest, self.source, self.output), 3)

        topic = (self.output / "topic" / "index.md").read_text(encoding="utf-8")
        self.assertIn('title = "Topic title"', topic)
        self.assertIn("date = 2024-01-01", topic)
        self.assertIn("lastmod = 2024-01-01", topic)
        self.assertIn('url = "/notes/topic/"', topic)
        self.assertIn('[Other alias](../other/)', topic)
        self.assertIn('[Private](../private/)', topic)
        self.assertIn('![diagram](<image.png>)', topic)
        self.assertIn('<slides.pdf#page=2>', topic)
        self.assertIn('download = "slides.pdf"', topic)
        self.assertNotIn("[[", topic)
        self.assertTrue((self.output / "topic" / "image.png").is_file())
        self.assertTrue((self.output / "topic" / "slides.pdf").is_file())
        other = (self.output / "other" / "index.md").read_text(encoding="utf-8")
        self.assertIn('title = "Other alias"', other)
        self.assertTrue((self.output / "private" / "index.md").is_file())

    def test_explicit_dates_and_paper_links(self):
        vault = self.root / "vault"
        resources = vault / "03 Resources"
        papers = resources / "Paper"
        papers.mkdir(parents=True)
        (resources / "Overview over my notes.md").write_text("- [[Dated]]\n", encoding="utf-8")
        (resources / "Dated.md").write_text(
            "---\ndate: 2024/01/02\n---\nSee [[paper2024]].\n",
            encoding="utf-8",
        )
        (papers / "paper2024.md").write_text(
            "---\nTitle: \"Paper\"\nURL: http://arxiv.org/abs/2306.05149\n---\n",
            encoding="utf-8",
        )
        self.set_obsidian(vault)

        self.assertEqual(publish(self.manifest, self.source, self.output), 2)

        dated = (self.output / "dated" / "index.md").read_text(encoding="utf-8")
        self.assertIn("date = 2024-01-02", dated)
        self.assertIn("lastmod = 2024-01-02", dated)
        self.assertIn("[Paper](../paper2024/)", dated)

        paper = (self.output / "paper2024" / "index.md").read_text(encoding="utf-8")
        self.assertIn('title = "Paper"', paper)
        self.assertIn('categories = ["References"]', paper)
        self.assertIn('build = {list = "never", render = "always"}', paper)
        self.assertIn('link = "https://arxiv.org/abs/2306.05149"', paper)

    def test_pulls_transitively_linked_notes(self):
        vault = self.root / "vault"
        resources = vault / "03 Resources"
        resources.mkdir(parents=True)
        (resources / "Overview over my notes.md").write_text(
            "# Science\n## Physics\n- [[A]]\n",
            encoding="utf-8",
        )
        (resources / "A.md").write_text(
            "Links to [[B]] and [[C|alias for C]].\n```\n[[Fenced]]\n```\n",
            encoding="utf-8",
        )
        (resources / "B.md").write_text("Links back to [[A]] and on to [[D]].\n", encoding="utf-8")
        (resources / "C.md").write_text("Leaf C\n", encoding="utf-8")
        (resources / "D.md").write_text("Leaf D\n", encoding="utf-8")
        (resources / "Fenced.md").write_text("Only inside a code fence\n", encoding="utf-8")
        (resources / "Unlinked.md").write_text("Never linked\n", encoding="utf-8")
        self.set_obsidian(vault)

        self.assertEqual(publish(self.manifest, self.source, self.output), 4)

        a = (self.output / "a" / "index.md").read_text(encoding="utf-8")
        self.assertIn("[B](../b/)", a)
        self.assertIn("[C](../c/)", a)
        self.assertIn("[[Fenced]]", a)
        b = (self.output / "b" / "index.md").read_text(encoding="utf-8")
        self.assertIn("[A](../a/)", b)
        self.assertIn("[D](../d/)", b)
        for slug in ("a", "b", "c", "d"):
            note = (self.output / slug / "index.md").read_text(encoding="utf-8")
            self.assertIn('categories = ["Physics"]', note)
        self.assertFalse((self.output / "fenced").exists())
        self.assertFalse((self.output / "unlinked").exists())

    def test_linked_notes_use_own_folder_category_and_hide_references(self):
        vault = self.root / "vault"
        resources = vault / "03 Resources"
        science = resources / "Science Topics"
        software = resources / "Software and Programming"
        papers = resources / "Paper"
        for folder in (science, software, papers):
            folder.mkdir(parents=True)
        (resources / "Overview over my notes.md").write_text(
            "# Overview\n## Physics\n- [[A]]\n## Software and Tooling\n- [[Fortran]]\n",
            encoding="utf-8",
        )
        (resources / "A.md").write_text("Links to [[B]] and [[paper2024]].\n", encoding="utf-8")
        (science / "B.md").write_text("Leaf B\n", encoding="utf-8")
        (software / "Fortran.md").write_text("Links to [[Tool]].\n", encoding="utf-8")
        (software / "Tool.md").write_text("Leaf tool\n", encoding="utf-8")
        (papers / "paper2024.md").write_text(
            "---\nTitle: \"Paper\"\nDOI: \"10.1234/test\"\n---\n",
            encoding="utf-8",
        )
        self.set_obsidian(vault)

        self.assertEqual(publish(self.manifest, self.source, self.output), 5)

        a = (self.output / "a" / "index.md").read_text(encoding="utf-8")
        self.assertIn('categories = ["Physics"]', a)
        self.assertIn("[B](../b/)", a)
        self.assertIn("[Paper](../paper2024/)", a)
        # B sits in its own folder, so it does not inherit A's category.
        b = (self.output / "b" / "index.md").read_text(encoding="utf-8")
        self.assertIn('categories = ["Science Topics"]', b)
        # Folder display names come from the TOC headings.
        fortran = (self.output / "fortran" / "index.md").read_text(encoding="utf-8")
        self.assertIn('categories = ["Software and Tooling"]', fortran)
        tool = (self.output / "tool" / "index.md").read_text(encoding="utf-8")
        self.assertIn('categories = ["Software and Tooling"]', tool)
        # Reference notes share one category and are hidden from list pages.
        paper = (self.output / "paper2024" / "index.md").read_text(encoding="utf-8")
        self.assertIn('categories = ["References"]', paper)
        self.assertIn('build = {list = "never", render = "always"}', paper)
        self.assertIn('link = "https://doi.org/10.1234/test"', paper)

    def test_categories_come_from_type_and_area_frontmatter(self):
        vault = self.root / "vault"
        resources = vault / "03 Resources"
        science = resources / "Science Topics"
        books = resources / "Textbooks"
        papers = resources / "Paper"
        for folder in (science, books, papers):
            folder.mkdir(parents=True)
        (resources / "Overview over my notes.md").write_text(
            "- [[Topic note]]\n- [[Book note]]\n",
            encoding="utf-8",
        )
        (science / "Topic note.md").write_text(
            "---\ntype:\n  - topic\narea: condensed matter\n---\nLinks [[Paper note]].\n",
            encoding="utf-8",
        )
        (books / "Book note.md").write_text(
            "---\ntype:\n  - textbook\n---\nBook body\n",
            encoding="utf-8",
        )
        (papers / "Paper note.md").write_text(
            "---\ntype:\n  - atomic\nDOI: \"10.1234/test\"\n---\nPaper body\n",
            encoding="utf-8",
        )
        self.set_obsidian(vault)

        self.assertEqual(publish(self.manifest, self.source, self.output), 3)

        topic = (self.output / "topic-note" / "index.md").read_text(encoding="utf-8")
        # The area value from Obsidian is used as the category name as-is.
        self.assertIn('categories = ["Condensed matter"]', topic)
        self.assertIn("[Paper note](../paper-note/)", topic)
        book = (self.output / "book-note" / "index.md").read_text(encoding="utf-8")
        self.assertIn('categories = ["Textbook"]', book)
        # A paper is a hidden reference even though it sits in the Paper folder
        # only by convention; the type drives it.
        paper = (self.output / "paper-note" / "index.md").read_text(encoding="utf-8")
        self.assertIn('categories = ["References"]', paper)
        self.assertIn('build = {list = "never", render = "always"}', paper)
        self.assertIn('link = "https://doi.org/10.1234/test"', paper)

    def test_summary_frontmatter_is_carried_over(self):
        vault = self.root / "vault"
        resources = vault / "03 Resources"
        books = resources / "Textbooks"
        books.mkdir(parents=True)
        (resources / "Overview over my notes.md").write_text(
            "- [[Book note]]\n- [[Quoted note]]\n- [[Plain note]]\n",
            encoding="utf-8",
        )
        (books / "Book note.md").write_text(
            "---\nTitle: \"Book note\"\ntype:\n  - textbook\n"
            "summary: >-\n"
            "  My reference book, worked through\n"
            "  chapter by chapter.\n---\nBook body\n",
            encoding="utf-8",
        )
        (resources / "Quoted note.md").write_text(
            "---\nsummary: \"A quoted one-liner.\"\n---\nQuoted body\n",
            encoding="utf-8",
        )
        (resources / "Plain note.md").write_text("Plain body\n", encoding="utf-8")
        self.set_obsidian(vault)

        self.assertEqual(publish(self.manifest, self.source, self.output), 3)

        book = (self.output / "book-note" / "index.md").read_text(encoding="utf-8")
        self.assertIn('summary = "My reference book, worked through chapter by chapter."', book)
        quoted = (self.output / "quoted-note" / "index.md").read_text(encoding="utf-8")
        self.assertIn('summary = "A quoted one-liner."', quoted)
        plain = (self.output / "plain-note" / "index.md").read_text(encoding="utf-8")
        self.assertNotIn("summary =", plain)

    def test_strips_flashcard_sections_from_obsidian_notes(self):
        vault = self.root / "vault"
        resources = vault / "03 Resources"
        resources.mkdir(parents=True)
        (resources / "Overview over my notes.md").write_text("- [[Topic]]\n", encoding="utf-8")
        (resources / "Topic.md").write_text(
            "Intro with [[Other]].\n"
            "\n"
            "---\n"
            "\n"
            "## Flashcards\n"
            "\n"
            "Question one::Answer one\n"
            "<!--SR:!2026-12-28,2,230-->\n"
            "\n"
            "### Nested\n"
            "Deep card::Deep answer\n"
            "\n"
            "---\n"
            "\n"
            "## References\n"
            "- [[Other]]: alias\n"
            "\n"
            "```\n"
            "## Flashcards\n"
            "```\n",
            encoding="utf-8",
        )
        (resources / "Other.md").write_text("Other body\n", encoding="utf-8")
        self.set_obsidian(vault)

        self.assertEqual(publish(self.manifest, self.source, self.output), 2)

        topic = (self.output / "topic" / "index.md").read_text(encoding="utf-8")
        self.assertIn("Intro with [Other](../other/)", topic)
        self.assertNotIn("Flashcards\n\nQuestion", topic)
        self.assertNotIn("Question one", topic)
        self.assertNotIn("::", topic)
        self.assertNotIn("<!--SR:", topic)
        self.assertNotIn("Deep card", topic)
        # The horizontal rule above the removed section goes with it.
        self.assertNotIn("---\n\n## References", topic)
        self.assertIn("## References", topic)
        self.assertIn("- [Other](../other/)", topic)
        # A heading inside a code fence is not a section heading.
        self.assertIn("```\n## Flashcards\n```", topic)

    def test_strips_lernkarten_section_at_end_of_note(self):
        vault = self.root / "vault"
        resources = vault / "03 Resources"
        resources.mkdir(parents=True)
        (resources / "Overview over my notes.md").write_text("- [[Recipe]]\n", encoding="utf-8")
        (resources / "Recipe.md").write_text(
            "Body text.\n"
            "\n"
            "---\n"
            "\n"
            "## Lernkarten\n"
            "\n"
            "Frage::Antwort\n",
            encoding="utf-8",
        )
        self.set_obsidian(vault)

        self.assertEqual(publish(self.manifest, self.source, self.output), 1)

        recipe = (self.output / "recipe" / "index.md").read_text(encoding="utf-8")
        self.assertIn("Body text.", recipe)
        self.assertNotIn("Lernkarten", recipe)
        self.assertNotIn("Frage", recipe)
        self.assertNotIn("---", recipe)
        self.assertTrue(recipe.endswith("Body text.\n"))

    def test_parse_simple_yaml_block_scalar_keeps_dash_lines(self):
        parsed = _parse_simple_yaml(
            "summary: >-\n  first line\n  - not a list item\nkey: value\n"
        )
        self.assertEqual(parsed["summary"], "first line - not a list item")
        self.assertEqual(parsed["key"], "value")

    def test_missing_toc_target_fails_before_clearing_output(self):
        vault = self.root / "vault"
        resources = vault / "03 Resources"
        resources.mkdir(parents=True)
        (resources / "Overview over my notes.md").write_text("- [[Missing]]\n", encoding="utf-8")
        (self.output / "keep-on-error").write_text("keep", encoding="utf-8")
        self.set_obsidian(vault)

        with self.assertRaises(PublishError):
            publish(self.manifest, self.source, self.output)

        self.assertTrue((self.output / "keep-on-error").is_file())


if __name__ == "__main__":
    unittest.main()
