+++
title = "Barely sufficient practices in scientific computing"
url = "/notes/leebarelysufficientpractices2021/"
categories = ["References"]
_build = {list = "never", render = "always"}
link = "https://doi.org/10.1016/j.patter.2021.100206"
date = 2026-12-20
lastmod = 2026-12-20
+++

URL: https://www.cell.com/patterns/abstract/S2666-3899(21)00016-7
Zotero Link: [Lee et al_2021_Barely sufficient practices in scientific computing.pdf](zotero://select/library/items/Y9AJ5TZU)
## Summary and high-level thoughts

> "Many results in the scientific literature now depend on software. Hypotheses are constructed based on the results of computational models. Data are gathered and analyzed using commercial packages, open source modules, and custom scripts. Software is critical to the accessibility and reusability of scientific data, and the verification of scientific methods."

propose a minimal subset of common software engineering principles that enable FAIRness of computational research (FAIR: findability, accessibility, interoperability, and reusability)

The principles are:
### Availability of software for others to use

In public repos, associated with a DOI (e.g. via Zenodo for every new version?)

With information on how to cite the software in a citation file ([see here](https://www.software.ac.uk/blog/2017-12-12-standard-format-citation-files))

Publication should be up-front, so that the software can be used without asking the author

Also, a license needs to be made available!
### Document setup,  use, and expectations of code

Barely sufficient documentation: documentation that enables an interested user to obtain a copy of the code, get it running and make productive use of the software

Software portability is an important problem to consider, but is also a complex problem that is often not in the scope of a researcher

But! Taking steps in documenting setup and requirements not only helps other people replicate the work, but also the original author coming back to a project after some time

### Version control

Its important for replication that the same version of the software is available that was used in the original publication.

### Test (mostly at unit level)

Behaviour of implemented algorithms can be tested at unit level.

If software is split up into small modules, those can be tested.

So testing software actually promotes good design of software!

End-to-end testing of toy problems provide confidence, that the whole system is correctly set up.

Tests should be part of the software's documentation, as they document the software expected behaviour

### Support or maintenance of the software clarified

Software will be reused, even it is marked as done or the project is finished (e.g. a PhD is finished with their thesis)

Make it clear what resources are available to sustain the software: Can be something like an issue tracker or a mailing list to collect requests and contributions (if there are resources available to further support the software) or the information that the software is not maintained (if there is no funding or the author is working on another project)
## Highlights

## Why I read this

- 2025/02/18: To summarise fully
- 2024/10/08: Pass 2, to get my notes back in and resummarise it