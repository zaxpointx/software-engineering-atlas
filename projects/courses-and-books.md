# Courses and books

The best free (and a few paid) ways to learn this material.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Operating Systems: Three Easy Pieces](#operating-systems-three-easy-pieces) | beginner | free | The free, readable OS textbook (virtualization, concurrency, persistence) with simulators and projects. |
| [Designing Data-Intensive Applications](#designing-data-intensive-applications) | intermediate | paid | Paid book that maps the trade-offs of databases, replication and streaming; the standard distributed-data text. |
| [Software Engineering at Google (free online book)](#software-engineering-at-google-free-online-book) | intermediate | free | Google's free book on keeping a huge codebase healthy over years: testing, review, dependencies. |
| [The Architecture of Open Source Applications](#the-architecture-of-open-source-applications) | intermediate | free | Free books where the builders of LLVM, Git, nginx and more explain their architectures. |
| [CMU 15-445 Database Systems and BusTub](#cmu-15-445-database-systems-and-bustub) | advanced | free | CMU's public database course: build a buffer pool, index and query engine in C++ with a public autograder. |
| [MIT 6.5840 Distributed Systems (labs in Go)](#mit-65840-distributed-systems-labs-in-go) | advanced | free | MIT's public distributed systems labs: build MapReduce and Raft in Go under randomized failure tests. |

### Operating Systems: Three Easy Pieces

`se-ostep` | **Who:** University of Wisconsin-Madison | **Level:** beginner | **Cost:** free | **License:** n/a (free PDF) | **Runs on your Mac or Linux laptop:** yes

**Topics:** operating-systems, concurrency, file-systems

- **What it is:** A free operating systems textbook organized around virtualization, concurrency and persistence, plus a newer security section; version 1.10 dates from November 2023 [KNOWN]. It promises to stay free in PDF form [KNOWN].
- **What makes it hard:** Some chapters end with homework, much of it using small simulators, and the authors publish their UW-Madison projects and xv6 labs [KNOWN].
- **What you learn:** You learn what the OS really does under your programs (scheduling, virtual memory, locks, file systems), which pairs directly with IT work [INFERRED].
- **Start here:** Read the virtualization chapters on processes and the CPU scheduler, then run the chapter's scheduler simulator homework.
- **Sources (opened 2026-12-19):** <https://pages.cs.wisc.edu/~remzi/OSTEP/>, <https://github.com/remzi-arpacidusseau/ostep-projects>, <https://pages.cs.wisc.edu/~remzi/OSTEP/Homework/homework.html> (opened 2026-12-22)

### Designing Data-Intensive Applications

`se-ddia` | **Who:** O'Reilly Media | **Level:** intermediate | **Cost:** paid | **License:** n/a | **Runs on your Mac or Linux laptop:** n/a

**Topics:** data-systems, replication, transactions

- **What it is:** A book by a Cambridge associate professor (with a co-author for the 2026 second edition) that compares the core ideas behind data storage and processing systems and explains their trade-offs and limits [KNOWN]. It is sold through bookstores [KNOWN]. We looked for free chapters on its home page and found none [UNKNOWN].
- **What makes it hard:** It ties academic research to real systems and sets out to dig deeper than buzzwords like CAP, eventual consistency and sharding [KNOWN]. Teach Yourself CS names it the recommended book for distributed systems [KNOWN].
- **What you learn:** It gives you a single mental map of replication, partitioning, transactions and stream processing that makes papers and docs easier to read [INFERRED].
- **Start here:** Check your school or public library for a copy, then read the Replication chapter (5 in the first edition, 6 in the second, out in 2026) alongside the Raft entry.
- **Sources (opened 2026-12-19):** <https://dataintensive.net/>, <https://teachyourselfcs.com/>, <https://martin.kleppmann.com/2026/03/24/designing-data-intensive-applications-2e.html> (opened 2026-12-22)

### Software Engineering at Google (free online book)

`se-swe-at-google` | **Who:** Google | **Level:** intermediate | **Cost:** free | **License:** CC BY-NC-ND 4.0 | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** engineering-practice, code-review, testing, scale

- **What it is:** A 2020 book, put together by three editors, about the practices Google uses to keep its codebase sustainable, free in HTML from the Abseil site [KNOWN].
- **What makes it hard:** It is about engineering over time and at scale (code review, testing, dependency management, deprecation), not about programming itself [KNOWN]. Few books describe practice inside a codebase that large [INFERRED].
- **What you learn:** You learn why the hard part of software is keeping it working for years with many people, which matters for any startup that grows [INFERRED].
- **Start here:** Read the chapters on testing and code review, then write a one-page review checklist for your own projects.
- **Sources (opened 2026-12-19):** <https://abseil.io/resources/swe-book>, <https://abseil.io/resources/swe-book/html/toc.html> (opened 2026-12-22)

### The Architecture of Open Source Applications

`se-aosa-book` | **Who:** AOSA book project (volunteer authors) | **Level:** intermediate | **Cost:** free | **License:** CC BY 3.0 | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** architecture, open-source, case-studies

- **What it is:** Four free books where builders explain the architecture of real projects: two AOSA volumes (LLVM, Git, nginx, SQLAlchemy, HDFS, GDB and more), The Performance of Open Source Applications, and 500 Lines or Less [KNOWN].
- **What makes it hard:** Each chapter is written by someone who built the system, explaining design choices and regrets [INFERRED]. Royalties from print copies go to Amnesty International [KNOWN].
- **What you learn:** It is the fastest way to see many real architectures side by side, and 500 Lines or Less gives small complete programs (a Python interpreter, a web crawler) you can rebuild [INFERRED].
- **Start here:** Read the LLVM chapter in Volume 1, then pick one 500 Lines or Less project and rebuild it from scratch without looking.
- **Sources (opened 2026-12-19):** <https://aosabook.org/en/>

### CMU 15-445 Database Systems and BusTub

`se-cmu-15-445` | **Who:** Carnegie Mellon University Database Group | **Level:** advanced | **Cost:** free | **License:** MIT (BusTub) | **Runs on your Mac or Linux laptop:** partly

**Topics:** databases, c++, storage-engines

- **What it is:** CMU's intro database systems course covers storage, indexes, transactions, recovery and query processing, with a linked YouTube lecture playlist [KNOWN]. Students build pieces of BusTub, an educational C++ database: buffer pool manager, index, query execution and concurrency control [KNOWN].
- **What makes it hard:** Non-CMU students may use the Gradescope autograder after CMU deadlines if they agree not to publish solutions [KNOWN]. macOS on Apple silicon is supported for development only; grading uses Ubuntu 24.04 [KNOWN].
- **What you learn:** You learn how a database actually works inside, from pages on disk to transactions, which makes you far better at using any database [INFERRED].
- **Start here:** Watch the first two lectures, then do Project 0 (C++ Primer) in an Ubuntu VM on your Mac.
- **Activity:** 5.2k stars; last push 2026-11-18 (GitHub API for cmu-db/bustub, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://15445.courses.cs.cmu.edu/fall2025/>, <https://15445.courses.cs.cmu.edu/fall2025/assignments.html>, <https://github.com/cmu-db/bustub>, <https://15445.courses.cs.cmu.edu/fall2025/faq.html> (opened 2026-12-22 through the Wayback Machine)

### MIT 6.5840 Distributed Systems (labs in Go)

`se-mit-6-5840` | **Who:** MIT CSAIL PDOS | **Level:** advanced | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** yes

**Topics:** distributed-systems, raft, go, labs

- **What it is:** MIT's graduate distributed systems course with public labs: MapReduce, a key-value server, Raft, a key-value store on Raft and a sharded key-value store [KNOWN]. Labs are in Go and tested with go test [KNOWN].
- **What makes it hard:** The Raft lab builds leader election, log replication, persistence and snapshots, and tests simulate lost and reordered messages under time limits (120 seconds per test, 600 seconds in total when graded) [KNOWN]. The lab page advises running the tests multiple times before submitting [KNOWN], likely because timing bugs may show up only in some runs [INFERRED].
- **What you learn:** You build a real consensus system and learn concurrency debugging the hard way, which is a common gate for systems jobs [INFERRED].
- **Start here:** Do the MapReduce lab first, and respect the course collaboration policy (do not publish solutions).
- **Sources (opened 2026-12-19):** <https://pdos.csail.mit.edu/6.824/>, <https://pdos.csail.mit.edu/6.824/labs/lab-raft1.html>, and the other labs, opened 2026-12-22: <https://pdos.csail.mit.edu/6.824/labs/lab-mr.html>, <https://pdos.csail.mit.edu/6.824/labs/lab-kvsrv1.html>, <https://pdos.csail.mit.edu/6.824/labs/lab-kvraft1.html>, <https://pdos.csail.mit.edu/6.824/labs/lab-shard1.html>
