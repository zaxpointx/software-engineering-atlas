# Practice and challenges

Build-it-yourself exercises with real feedback.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Build Your Own X](#build-your-own-x) | beginner | free | A huge curated list of tutorials for rebuilding Git, Docker, databases, shells and more from scratch. |
| [Gossip Glomers distributed systems challenges](#gossip-glomers-distributed-systems-challenges) | intermediate | free | Six hands-on distributed systems puzzles tested by a Jepsen-based simulator on your own laptop. |

### Build Your Own X

`se-build-your-own-x` | **Who:** CodeCrafters | **Level:** beginner | **Cost:** free | **License:** CC0-1.0 | **Runs on your Mac or Linux laptop:** yes

**Topics:** projects, from-scratch, portfolio

- **What it is:** A curated list of tutorials for rebuilding real technologies from scratch: databases, Git, Docker, operating systems, shells, web browsers, programming languages, network stacks, regex engines and more [KNOWN].
- **What makes it hard:** The approach is 'what I cannot create, I do not understand': you rebuild a small version of the real thing [INFERRED]. It came first in a [GitHub search sorted by stars](https://github.com/search?q=stars%3A%3E300000&type=repositories&s=stars&o=desc) on 2026-12-22 [KNOWN].
- **What you learn:** You get a menu of projects that each teach one deep system, good for portfolio pieces [INFERRED]. Tutorial quality varies by author, so pick ones from reputable sources [INFERRED].
- **Start here:** Pick the 'Git' or 'Shell' section and finish one tutorial end to end in a weekend.
- **Activity:** 570k stars; last push 2026-11-19 (GitHub API for codecrafters-io/build-your-own-x, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://github.com/codecrafters-io/build-your-own-x>

### Gossip Glomers distributed systems challenges

`se-gossip-glomers` | **Who:** Fly.io with Jepsen | **Level:** intermediate | **Cost:** free | **License:** EPL-1.0 or later (Maelstrom) | **Runs on your Mac or Linux laptop:** yes

**Topics:** distributed-systems, challenges, fault-injection | **Most students don't know this one**

- **What it is:** Six challenges (echo, unique IDs, broadcast, grow-only counter, Kafka-style log, totally-available transactions) built with the author of Jepsen and run on Maelstrom [KNOWN].
- **What makes it hard:** Maelstrom routes messages between your nodes, injects failures and checks the results against consistency rules, using the Jepsen testing library [KNOWN]. That puts Jepsen-style testing within reach of a laptop [INFERRED]. It is language agnostic: nodes read and write JSON over standard input and output [KNOWN].
- **What you learn:** You feel partitions and message loss firsthand and learn why simple designs break, in small steps [INFERRED]. Cost is not stated on the page. Maelstrom is open source, under the [Eclipse Public License 1.0](https://github.com/jepsen-io/maelstrom) [KNOWN].
- **Start here:** Install a Java runtime, download a Maelstrom release, and pass challenge 1 (Echo) in Go or Python.
- **Activity:** 3.8k stars for Maelstrom; last push 2026-07-10 (GitHub API for jepsen-io/maelstrom, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://fly.io/dist-sys/>, <https://github.com/jepsen-io/maelstrom>
