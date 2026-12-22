# Simulation frameworks

Codes that model reactors, particles, grids and physics.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [OpenMC: open-source Monte Carlo reactor physics](#openmc-open-source-monte-carlo-reactor-physics) | intermediate | free | An MIT and Argonne open-source Monte Carlo code for nuclear reactor physics, with a Python API you can run on a laptop. |
| [Geant4: simulating particles passing through matter](#geant4-simulating-particles-passing-through-matter) | advanced | free | CERN's 20-plus-year-old C++ toolkit for simulating radiation in matter, used from the LHC to satellites to cancer therapy. |

### OpenMC: open-source Monte Carlo reactor physics

`se-openmc` | **Who:** MIT and Argonne National Laboratory, with community contributors | **Level:** intermediate | **Cost:** free | **License:** MIT/X | **Runs on your Mac or Linux laptop:** yes

**Topics:** nuclear, monte-carlo, python-api, simulation | **Most students don't know this one**

- **What it is:** OpenMC is a Monte Carlo neutron and photon transport code, started by MIT's reactor physics group in 2011, supporting geometry built from simple solids (CSG) or CAD models and hybrid MPI plus OpenMP parallelism [KNOWN]. People use it for reactor and fusion analysis [INFERRED].
- **What makes it hard:** Many older codes do not scale well on parallel computers, so OpenMC was built from scratch around scalable algorithms and modern software design [KNOWN]. It has a Python API and an open MIT/X license [KNOWN]. Older reactor codes were also often closed, export-sensitive and Fortran-heavy [INFERRED]. Monte Carlo transport has irregular memory access that is hard to make fast on GPUs [INFERRED].
- **What you learn:** You learn how a modern scientific code pairs a fast C++ core with a Python front end for building models [INFERRED].
- **Start here:** Install OpenMC with conda per its Quick Install Guide, then run the 'pin cell' example from the documentation and read the k-effective result.
- **Activity:** 1.2k stars; last push 2026-12-19 (GitHub API for openmc-dev/openmc, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://docs.openmc.org/>, <https://github.com/openmc-dev/openmc>, <https://www.osti.gov/biblio/1564957>

### Geant4: simulating particles passing through matter

`se-geant4` | **Who:** Geant4 international collaboration (CERN and partners) | **Level:** advanced | **Cost:** free | **License:** Geant4 Software License 1.0 (permissive, with notice and naming conditions) | **Runs on your Mac or Linux laptop:** yes

**Topics:** monte-carlo, physics-simulation, c++, toolkits

- **What it is:** Geant4 is a C++ toolkit that simulates how particles and radiation travel through matter, used by the LHC experiments ALICE, ATLAS, CMS and LHCb, ESA space radiation tools and medical physics tools like GATE and TOPAS [KNOWN].
- **What makes it hard:** One codebase serves detector design, studies of space radiation on satellites, and medical physics [KNOWN]. That makes validation against experiment central [INFERRED]. The first of its [three main reference papers](https://github.com/Geant4/geant4/blob/master/README.rst) dates to 2003 [KNOWN], so it is a long-lived framework, and it likely has a huge user base [INFERRED].
- **What you learn:** You learn plugin-style physics lists, Monte Carlo simulation design and how a toolkit (not an app) is structured [INFERRED].
- **Start here:** Install Geant4 (conda-forge or source), build and run basic example B1 from the Geant4 examples, and change the target material in its detector construction file.
- **Activity:** 896 stars; last push 2026-12-04 (GitHub API for Geant4/geant4, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://geant4.web.cern.ch/about/>, <https://github.com/Geant4/geant4>
