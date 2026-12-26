+++
title = "Datalad"
url = "/notes/datalad/"
categories = ["Software and Tooling"]
date = 2026-12-26
lastmod = 2026-12-26
+++


**In one sentence:**

### Self-test and recall questions
*Try to answer before reading further; the answer location is in parentheses.*
- [ ]

### Open questions
- How does the RIA layout work internally (ria-layout-version, error_logs, orphaned annexes)?
-


---

## Summary and intuition
From their [Website](https://www.datalad.org/):

> DataLad is a free and open source distributed data management system that keeps track of your data, creates structure, ensures reproducibility, supports collaboration, and integrates with widely used data infrastructure.

DataLad is the tool side of [FAIR Research and Data Management](../fair-research-and-data-management/).


---

## Definitions and notation
*The commands you keep looking up, in one place.*

| Command | Meaning |
| ------ | ------- |
| `datalad create-sibling-ria "ria+file://${DATA}" -s ria --alias NAME` | create a RIA store sibling for the dataset |
| `datalad push --to ria` | push dataset (git + annex) to the store |
| `datalad clone ria+file://${DATA}#~NAME` | clone from the store by alias (local) |
| `datalad clone ria+ssh://host/path#~NAME` | clone from the store by alias (remote machine) |


---

## Derivations
*The working workflows, as actually used on the cluster.*

### Using datalad for cluster calculations
Example workflow:
- [FAIRly big: A framework for computationally reproducible processing of large-scale data](../wagnerfairlybigframework2022/)

### How to start with a ria-store
Creating an empty RIA store:
https://knowledge-base.psychoinformatics.de/kbi/0029/index.html

Do that on the cluster, in particular:
```bash
mkdir ria-store
mkdir -p ria-store/error_logs
echo "1" > ria-store/ria-layout-version
```

Add to bashrc:
```bash
export DATA=/afs/physnet.uni-hamburg.de/users/th1_we/tsievers/ria-store
```

In a dataset:
```bash
datalad create-sibling-ria "ria+file://${DATA}" -s ria --alias test-dataset
datalad push --to ria
```
Can then clone (and from the new position push back to that to!):
```bash
datalad clone ria+file://${DATA}#~test-dataset
```

Can then clone on another machine:
```bash
datalad clone ria+ssh://login2.physnet.uni-hamburg.de/afs/physnet.uni-hamburg.de/users/th1_we/tsievers/ria-store#~test-dataset
```
And push:
```bash
datalad push --to origin
```

When added to ~/.ssh/config (this is better, so multiple people can use it):
```bash
Host login?.physnet.uni-hamburg.de
	User tsievers
```


---

## Connections
*Related topics in the vault: what this note explains, and what it needs.*

- [FAIR Research and Data Management](../fair-research-and-data-management/): DataLad is the tool implementing FAIR data handling
- [Useful SLURM commands](../useful-slurm-commands/): the cluster context where the ria-store lives


---

## Flashcards
*Spaced repetition: add `flashcards` to the note's tags in frontmatter to activate the plugin, then write cards as `Question::Answer` (or multi-line with `?` on its own line).*

---

## References
- [DataLad: distributed system for joint management of code, data, and their relationship](../halchenkodataladdistributedsystem2021/)
- Handbook: https://handbook.datalad.org/en/latest/
