# Verification and testing

How the best teams prove software works: coverage, fault injection, simulation, model checking.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [How SQLite Is Tested (590x more test code than product code)](#how-sqlite-is-tested-590x-more-test-code-than-product-code) | intermediate | free | SQLite's public testing page: 100% MC/DC coverage, simulated power loss and out-of-memory, and 590x more test code than library code. |
| [FoundationDB deterministic simulation testing](#foundationdb-deterministic-simulation-testing) | advanced | free | FoundationDB runs whole clusters inside one deterministic process to find rare distributed bugs, about a trillion CPU-hours so far. |
| [TLA+ and how AWS used formal methods](#tla-and-how-aws-used-formal-methods) | advanced | free | AWS found deep bugs in S3 and DynamoDB designs by writing TLA+ specs; the tools are free and learnable in weeks. |

### How SQLite Is Tested (590x more test code than product code)

`se-sqlite-testing` | **Who:** SQLite development team | **Level:** intermediate | **Cost:** free | **License:** public domain (core); TH3 test suite proprietary | **Runs on your Mac or Linux laptop:** yes

**Topics:** testing, coverage, fault-injection, databases | **Most students don't know this one**

- **What it is:** A public page that explains how the SQLite database engine is tested: four harnesses (TCL tests, TH3, SQL Logic Test, dbsqlfuzz) and test code roughly 590 times larger than the 155.8 KSLOC library [KNOWN]. SQLite itself is dedicated to the public domain [KNOWN].
- **What makes it hard:** SQLite claims 100% branch coverage and 100% MC/DC (modified condition/decision coverage) of its core, using testcase() macros to prove every boolean condition takes every outcome [KNOWN]. It deliberately simulates out-of-memory failures, I/O errors and power loss mid-write, and requires the database to either finish or roll back cleanly and pass an integrity check [KNOWN]. MC/DC is the coverage level demanded of avionics software, which is rare for an open-source project [INFERRED].
- **What you learn:** You see what 'tested' really means at the highest level: fault injection, crash simulation, cross-checking answers against other databases, and coverage measurement [INFERRED]. The failure-injection loop pattern (fail allocation N, then N+1, and so on) is a technique you can copy into your own projects [INFERRED].
- **Start here:** Read sections 1 to 4 of https://www.sqlite.org/testing.html, then write a tiny C or Python wrapper around malloc or file writes that fails on the Nth call and loop N upward against one of your own programs.
- **Sources (opened 2026-12-19):** <https://www.sqlite.org/testing.html>, <https://www.sqlite.org/copyright.html>

### FoundationDB deterministic simulation testing

`se-foundationdb-simulation` | **Who:** Apple (FoundationDB project) | **Level:** advanced | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** deterministic-simulation, distributed-databases, fault-injection | **Most students don't know this one**

- **What it is:** FoundationDB is a distributed transactional key-value store whose testing runs an entire cluster deterministically inside one single-threaded process, using its Flow coroutine runtime [KNOWN].
- **What makes it hard:** The simulator models machines, disks and networks and injects connection failures, reboots, slow machines and 'swizzle-clogging' (clogging and unclogging random nodes' network links in random order) [KNOWN]. Tens of thousands of simulations run every night, and the team estimates about one trillion CPU-hours of simulation in total [KNOWN]. Because every run is repeatable from a seed, a one-in-a-billion race condition can be replayed exactly [INFERRED].
- **What you learn:** This is the origin story of deterministic simulation testing (DST), the idea later adopted by TigerBeetle and the company Antithesis [INFERRED]. You learn why real time, real networks and real threads make distributed bugs unreproducible, and how to design code so they can be swapped for fakes [INFERRED].
- **Start here:** Read the testing page, then refactor one small program of yours so that time, randomness and I/O all come through one interface you can replace with a seeded fake.
- **Activity:** 16.9k stars; last push 2026-12-19 (GitHub API for apple/foundationdb, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://apple.github.io/foundationdb/testing.html>, <https://github.com/apple/foundationdb>

### TLA+ and how AWS used formal methods

`se-tla-plus-amazon` | **Who:** Amazon Web Services (paper); TLA+ Foundation (tools) | **Level:** advanced | **Cost:** free | **License:** MIT (TLA+ tools) | **Runs on your Mac or Linux laptop:** yes

**Topics:** formal-methods, model-checking, design | **Most students don't know this one**

- **What it is:** A public paper, 'Use of Formal Methods at Amazon Web Services', reports AWS engineers writing TLA+ specifications for S3, DynamoDB and EBS designs and checking them with the TLC model checker [KNOWN].
- **What makes it hard:** The DynamoDB replication spec found a data-loss bug whose shortest error trace was 35 high-level steps, far beyond what normal testing would hit [KNOWN]. Engineers from entry level to Principal learned TLA+ and got useful results in 2 to 3 weeks [KNOWN].
- **What you learn:** You learn to check a design before writing code, and that a few hundred lines of spec can find bugs in billion-user systems [INFERRED]. TLA+ is free with a VS Code extension, so a student can start this week [KNOWN].
- **Start here:** Read the 2014 AWS paper, install the TLA+ VS Code extension, and model a two-process lock or a bank transfer, then let TLC find the race.
- **Activity:** 3.5k stars; last push 2026-12-16 (GitHub API for tlaplus/tlaplus, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf>, <https://lamport.azurewebsites.net/tla/tla.html>, <https://github.com/tlaplus/tlaplus>
