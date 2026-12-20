+++
title = "Datalad"
url = "/notes/datalad/"
categories = ["Software Testing and Development"]
date = 2026-09-08
lastmod = 2026-09-08
+++
From their [Website](https://www.datalad.org/):

> DataLad is a free and open source distributed data management system that keeps track of your data, creates structure, ensures reproducibility, supports collaboration, and integrates with widely used data infrastructure.

Handbook: https://handbook.datalad.org/en/latest/

Datalad is  [FAIR Research and Data Management](../fair-research-and-data-management/)

When using Datalad, [DataLad: distributed system for joint management of code, data, and their relationship](<https://doi.org/10.21105/joss.03262>) should be cited.

# Using datalad for cluster calculations

Example workflow:
- [FAIRly big: A framework for computationally reproducible processing of large-scale data](<https://doi.org/10.1101/2021.10.12.464122>)

## How to start with a ria-store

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
