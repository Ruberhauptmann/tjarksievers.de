+++
title = "Useful SLURM commands"
url = "/notes/useful-slurm-commands/"
categories = ["Software and Tooling"]
tags = ["flashcards/tools"]
date = 2026-12-26
lastmod = 2026-12-26
+++

**Status legend:** `stub` (links only) → `collecting` (papers gathered) → `learning` (summary exists, gaps known) → `solid` (could teach it)

**In one sentence:**

### Self-test and recall questions
*Try to answer before reading further; the answer location is in parentheses.*
- [ ]

### Remaining to do / to understand
-

---

## Summary and intuition
*Plain language first, formulas only where they carry the idea.*

###

---

## Definitions and notation
*The commands you keep looking up, in one place.*

| Command | Meaning |
| ------ | ------- |
| `squeue --format "%.18A %.9P %.8j %.8u %.2t %.10M %.6D %R" -u $USER --iterate=60` | show the real job IDs of task arrays |
| `squeue -u $USER --iterate=60` | show all my jobs, updating |
| `reportseff -u $USER --since d=1` | job efficiency (time, memory, CPU) since one day |

---

## Derivations
### Show the real job ids of task arrays:
```Bash
squeue --format "%.18A %.9P %.8j %.8u %.2t %.10M %.6D %R" -u $USER --iterate=60
```
Show all jobs running:
```Bash
squeue -u $USER --iterate=60
```
[reportseff](https://github.com/troycomi/reportseff) to see efficiency of jobs (here since 1 day):
```Bash
reportseff -u $USER --since d=1
```

---

## Connections
*Related topics in the vault: what this note explains, and what it needs.*

- [Datalad](../datalad/): the ria-store workflow lives on the same cluster

---

## Flashcards
*Spaced repetition: this note is tagged `flashcards/tools`, cards are `Question::Answer`.*

How do you see the real job IDs of task arrays in squeue?::Use a format with the array ID column: `squeue --format "%.18A %.9P %.8j %.8u %.2t %.10M %.6D %R" -u $USER --iterate=60`.

How do you check the efficiency of your SLURM jobs?::`reportseff -u $USER --since d=1` (time, memory and CPU efficiency per job).

---

## References
- [reportseff](https://github.com/troycomi/reportseff)
