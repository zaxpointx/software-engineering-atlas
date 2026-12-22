# Databases and storage

Software that must never lose or corrupt data.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [TigerBeetle TIGER_STYLE and the VOPR simulator](#tigerbeetle-tiger_style-and-the-vopr-simulator) | advanced | free | TigerBeetle's public style guide (NASA-style rules, two asserts per function) and its seed-replayable fault simulator. |

### TigerBeetle TIGER_STYLE and the VOPR simulator

`se-tigerbeetle-tiger-style` | **Who:** TigerBeetle | **Level:** advanced | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** yes

**Topics:** safety-critical-style, assertions, deterministic-simulation, zig | **Most students don't know this one**

- **What it is:** TigerBeetle is a financial transactions database written in Zig, and TIGER_STYLE is its public engineering style guide built on NASA's Power of Ten rules for safety-critical code [KNOWN]. Its deterministic simulator, the VOPR, stubs out clock, network and disk and injects faults from a seed [KNOWN].
- **What makes it hard:** The rules are strict: no recursion, a fixed upper bound on every loop and queue, all memory allocated at startup, at least two assertions per function on average, a hard 70-line limit per function, and a 'zero technical debt' policy [KNOWN]. Assertions stay on in production because stopping is better than running in a wrong state [KNOWN]. One minute of VOPR time is said to equal days of real-world testing, and any failure replays from its seed and Git commit [KNOWN].
- **What you learn:** You get a concrete, copyable rulebook for writing code that is safe by construction, plus a working modern example of simulation testing that you can read in one repository [INFERRED]. Jepsen also published an analysis of TigerBeetle in 2025, so you can compare the team's claims with an outside test [KNOWN].
- **Start here:** Read TIGER_STYLE.md top to bottom, then rewrite one of your own functions to obey three rules: bounded loops, asserted arguments, and under 70 lines. Try the live simulator at sim.tigerbeetle.com linked from vopr.md.
- **Activity:** 17.6k stars; last push 2026-12-18 (GitHub API for tigerbeetle/tigerbeetle, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://raw.githubusercontent.com/tigerbeetle/tigerbeetle/main/docs/TIGER_STYLE.md>, <https://raw.githubusercontent.com/tigerbeetle/tigerbeetle/main/docs/internals/vopr.md>, <https://github.com/tigerbeetle/tigerbeetle>, <https://jepsen.io/analyses>
