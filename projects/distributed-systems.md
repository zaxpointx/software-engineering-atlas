# Distributed systems

Many machines that must agree, survive failures and stay correct.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Raft consensus algorithm and the etcd raft library](#raft-consensus-algorithm-and-the-etcd-raft-library) | intermediate | free | Raft is the understandable consensus algorithm behind etcd and Kubernetes, with a browser visualization to learn from. |
| [Google's classic systems papers (Spanner, Dapper and peers)](#googles-classic-systems-papers-spanner-dapper-and-peers) | advanced | free | Google's public papers on Spanner and Dapper, the ancestors of global SQL databases and modern tracing. |
| [Jepsen analyses of distributed databases](#jepsen-analyses-of-distributed-databases) | advanced | free | Public reports that test real databases under network faults and show where their consistency claims break. |

### Raft consensus algorithm and the etcd raft library

`se-raft-consensus` | **Who:** Stanford (paper) and etcd project (library) | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 (etcd raft) | **Runs on your Mac or Linux laptop:** yes

**Topics:** consensus, replication, go

- **What it is:** Raft is a consensus algorithm designed to be easy to understand while matching Paxos in fault tolerance and performance; its paper won a Best Paper Award at USENIX ATC 2014 [KNOWN]. The etcd raft library, written in Go, says it powers etcd, Kubernetes, CockroachDB, TiDB and others [KNOWN].
- **What makes it hard:** Consensus (getting machines to agree despite crashes and lost messages) is famously subtle [INFERRED]. Raft was designed to be easy to understand [KNOWN]. The etcd library models Raft as a deterministic state machine and leaves network and storage to the user, which makes it testable [KNOWN].
- **What you learn:** You learn leader election, log replication and safety arguments, which underpin most modern cloud control planes [INFERRED]. Comparing the paper with a production library shows how much engineering sits around a clean algorithm [INFERRED].
- **Start here:** Play with the RaftScope visualization on raft.github.io, crash the leader, and predict who wins the next election before reading section 5 of the paper.
- **Activity:** 1.2k stars; last push 2026-12-11 (GitHub API for etcd-io/raft, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://raft.github.io/>, <https://github.com/etcd-io/raft>

### Google's classic systems papers (Spanner, Dapper and peers)

`se-google-systems-papers` | **Who:** Google Research | **Level:** advanced | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** papers, global-databases, tracing, clocks

- **What it is:** Google publishes papers on its internal systems; Spanner (OSDI 2012) was the first system to distribute data at global scale with externally consistent transactions, using a time API that exposes clock uncertainty [KNOWN]. Dapper (2010) describes Google's low-overhead production tracing system based on sampling [KNOWN].
- **What makes it hard:** Spanner treats clock uncertainty as a first-class value through a time API its paper calls novel [KNOWN]. That was a rare idea at the time [INFERRED]. Dapper became the template for modern distributed tracing tools [INFERRED]. MapReduce, Bigtable and Borg papers from the same site shaped the open-source big-data and Kubernetes worlds [INFERRED].
- **What you learn:** Reading primary papers teaches you to separate the core idea from engineering detail, and to see where today's tools (Hadoop, OpenTelemetry, Kubernetes) came from [INFERRED].
- **Start here:** Read the Dapper paper first (shorter and very practical), then sections 1 to 4 of Spanner, and write one paragraph on what problem each solved.
- **Sources (opened 2026-12-19):** <https://research.google/pubs/spanner-googles-globally-distributed-database-2/>, <https://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/>

### Jepsen analyses of distributed databases

`se-jepsen-analyses` | **Who:** Jepsen | **Level:** advanced | **Cost:** free | **License:** n/a (reports); EPL-1.0 (Jepsen library) | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** consistency, fault-injection, databases

- **What it is:** Jepsen publishes detailed public analyses of databases, coordination services and queues, checking for replica divergence, data loss and stale reads [KNOWN]. Reports from 2025 and 2026 include TigerBeetle, Amazon RDS for PostgreSQL, NATS, MariaDB Galera Cluster, Orkes Conductor and ParticleDB, the newest one listed on 2026-12-22 [KNOWN].
- **What makes it hard:** Jepsen runs real software on real clusters, injects network partitions and clock drift, and checks randomly generated operation histories against a model of correct behavior [KNOWN]. Many reports show well-known products failing to deliver the consistency their docs claim [INFERRED].
- **What you learn:** You learn to read consistency claims with skepticism and to understand terms like linearizable, serializable and snapshot isolation through real failures [INFERRED]. The reports are also a model of clear, evidence-based technical writing [INFERRED].
- **Start here:** Read one full analysis (the 2025 TigerBeetle report is a good pairing with entry se-tigerbeetle-tiger-style) and list every anomaly name you did not know.
- **Activity:** 7.6k stars; last push 2026-12-17 (GitHub API for jepsen-io/jepsen, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://jepsen.io/analyses>, <https://github.com/jepsen-io/jepsen>
