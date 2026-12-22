# HPC and performance portability

One code base that runs fast on CPUs and on GPUs from different vendors.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Legion: data-centric task-based parallel runtime](#legion-data-centric-task-based-parallel-runtime) | advanced | free | A task-based runtime from Stanford and LANL that infers parallelism from how tasks use data, separating correctness from performance tuning. |

### Legion: data-centric task-based parallel runtime

`se-legion` | **Who:** Stanford University with Los Alamos National Laboratory, SLAC and NVIDIA | **Level:** advanced | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** task-parallelism, runtime-systems, distributed, data-model | **Most students don't know this one**

- **What it is:** Legion is a programming model and runtime where programs are trees of tasks that declare which 'logical regions' of data they read or write, and the runtime infers parallelism and data movement [KNOWN].
- **What makes it hard:** Unlike MPI, where the programmer moves data by hand, Legion separates correctness from performance: separate 'mapper' code decides which processor runs a task and which memory holds data, and Legion guarantees that mapping choices affect only speed, not correctness [KNOWN]. Building a runtime that tracks data dependencies dynamically across thousands of nodes is a deep systems problem [INFERRED].
- **What you learn:** You learn a genuinely different mental model of parallel programming (declare data use, let the runtime schedule), which also underlies NVIDIA's Legate [INFERRED].
- **Start here:** Read the Legion overview page, then the Hello World and Tasks and Futures tutorials, and compare in a few sentences how you would write the same thing in MPI.
- **Activity:** 781 stars; last push 2026-12-18 (GitHub API for StanfordLegion/legion, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://legion.stanford.edu/overview>, <https://legion.stanford.edu/tutorial/hello_world.html>, <https://github.com/StanfordLegion/legion>
