# Software engineering atlas

How the hardest software gets built, tested and kept running, and what you can copy from it. Every entry says what the thing is, what makes it hard, what you learn, and one first step.

> Independent learning project. Not affiliated with, sponsored by or endorsed by any lab, agency or company listed here. Public sources only.

**The big lesson:** hard software is rarely hard because of clever code. It has to stay correct when things fail (SQLite, FoundationDB), or it can't be walked over and fixed (spacecraft). The teams that manage it put serious work into testing. [INFERRED]

## Start here

- **Something is broken and you don't know what to search for?** [What's this problem called?](guides/whats-this-called.md) turns 29 symptoms into names, first moves and sources.
- **Building something this week?** Read [building software in 2026](guides/building-software-in-2026.md): what changed with AI agents, and rules to build by.
- **Building with AI agents?** Read the [agent architecture teardown](guides/agent-architecture-teardown/README.md).
- **Want to see real testing?** Read [how SQLite is tested](projects/verification-and-testing.md#how-sqlite-is-tested-590x-more-test-code-than-product-code).
- **Want a course?** Open [courses and books](projects/courses-and-books.md). Most are free.
- **Want to build to learn?** Open [practice and challenges](projects/practice-and-challenges.md).

## Projects by topic

| Page | Entries | What it covers |
|---|---|---|
| [Testing and proof](projects/verification-and-testing.md) | 3 | How strong teams show that software works. |
| [Distributed systems](projects/distributed-systems.md) | 3 | Many machines that must agree and survive failure. |
| [Databases](projects/databases-and-storage.md) | 1 | Software that must never lose data. |
| [Operating systems](projects/operating-systems.md) | 2 | The layer everything else trusts. |
| [Compilers and languages](projects/compilers-and-languages.md) | 2 | Programs that turn programs into programs. |
| [Running it in production](projects/reliability-and-operations.md) | 4 | Outages, on-call and what teams learn from them. |
| [Flight software](projects/flight-and-safety-critical.md) | 2 | Code that flies spacecraft. |
| [Data at scale](projects/data-and-io.md) | 2 | Moving and storing huge amounts of science data. |
| [Simulation](projects/simulation-frameworks.md) | 2 | Modeling reactors and particles. |
| [Big science](projects/science-at-scale.md) | 2 | Software behind the LHC and gravitational waves. |
| [Parallel programming](projects/hpc-performance-portability.md) | 1 | Tasks and data on very large machines. |
| [Classic code to read](projects/classic-code-reading.md) | 3 | Small, famous code that teaches by example. |
| [Practice guides](projects/engineering-practice-guides.md) | 5 | How NASA and research teams say to build software. |
| [Courses and books](projects/courses-and-books.md) | 6 | Good ways to learn this material. |
| [Practice](projects/practice-and-challenges.md) | 2 | Build-it-yourself exercises. |

## A path through it

1. **Foundations:** [Operating Systems: Three Easy Pieces](projects/courses-and-books.md), then [Crafting Interpreters](projects/compilers-and-languages.md).
2. **Testing:** [SQLite](projects/verification-and-testing.md), the [JPL Power of Ten rules](projects/engineering-practice-guides.md), then [TigerBeetle's style guide](projects/databases-and-storage.md).
3. **Distributed systems:** [Raft](projects/distributed-systems.md), [Gossip Glomers](projects/practice-and-challenges.md), then the [MIT 6.5840 labs](projects/courses-and-books.md).
4. **Safety-critical:** [F Prime](projects/flight-and-safety-critical.md) and the [NASA software handbook](projects/engineering-practice-guides.md).

At each step, build the smallest thing that works and write down what surprised you. [INFERRED]

## Made at the national labs

These teach the same lessons but live in the [national labs atlas](https://github.com/zaxpointx/national-labs-atlas): Kokkos, MFEM, PETSc, Trilinos, Spack, Charliecloud, E4S, Flux, AMReX, MOOSE, GridLAB-D, SCREAM and EPICS. [ADIOS2](https://github.com/zaxpointx/ornl-public-tech-research/blob/main/projects/adios2.md) and the [Frontier user docs](https://github.com/zaxpointx/ornl-public-tech-research/blob/main/projects/olcf-user-docs.md) are in the ORNL atlas, which also has a guide to [ORNL's engineering patterns](https://github.com/zaxpointx/ornl-public-tech-research/blob/main/lessons/engineering-patterns.md).

## Search it

```bash
python3 scripts/search.py testing
```

Add `--full` to search the page text too, or `--json` for an agent. `index/entries.csv` lists every checked entry. `index/leads.csv` lists projects we have heard of but not checked, so treat those as names to look into.

## How far to trust a page

- **[KNOWN]**: the linked source says it.
- **[INFERRED]**: our reasoning.
- **[UNKNOWN]**: we looked and did not find it.

A lab describing its own project counts as the lab's claim, not as independent proof. "We ran it: no" means exactly that.

## The other atlases

- [ORNL atlas](https://github.com/zaxpointx/ornl-public-tech-research): Oak Ridge National Laboratory only.
- [National labs atlas](https://github.com/zaxpointx/national-labs-atlas): the other DOE labs and Y-12.
- [Cyber atlas](https://github.com/zaxpointx/cyber-learning-atlas): attacks, defenses, incidents, tools and hands-on labs.

Rules for agents are in [AGENTS.md](AGENTS.md). Writing is CC BY 4.0 and scripts are MIT, see [LICENSE](LICENSE).
