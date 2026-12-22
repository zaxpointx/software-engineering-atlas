# Building software in 2026

How people are really building now, as of 2026-12-21. The security half is in the cyber atlas: [securing software in 2026](https://github.com/zaxpointx/cyber-learning-atlas/blob/main/guides/securing-software-in-2026.md). Every source was opened on 2026-12-21 unless a line says otherwise. It will age fast, so recheck anything here after about March 2027.

## The short version

Writing code got cheap. Knowing whether it's right, and keeping your build pipeline from being turned against you, is now the hard part. [INFERRED: the first half from everything below, the pipeline half from [securing software in 2026](https://github.com/zaxpointx/cyber-learning-atlas/blob/main/guides/securing-software-in-2026.md)]

## How people build now

The bold openers are our own reading [INFERRED]. The tag at the end of each point covers the facts after the opener.

- **Agents are normal, trust is not.** In Stack Overflow's 2026 survey of 30,903 people, 66% use coding assistants or agents and 26% use automated agent workflows. About 7% trust AI output for important work decisions, while 48% trust it when they can easily check it. [KNOWN, through a news report: [The Register, 2026-10-10](https://www.theregister.com/a/5301662)]
- **Nobody has a clean number for the speedup.** METR's early 2025 trial found experienced developers were 19% slower with AI. Its follow-up leaned toward a speedup, but the ranges included zero, and METR calls the data unreliable, mainly because more developers would not take part if it meant working without AI. METR thinks a speedup is now likely but can't say how big. [KNOWN: [METR, 2026-02-24](https://metr.org/blog/2026-02-24-uplift-update/)] So distrust anyone quoting one confident figure. [INFERRED]
- **Specs help you think, but they're not proof.** A study of 88,052 pull requests found no fewer defects when a change was tied to a spec or ticket. The catch: it mostly measured links to tickets, and it says spec-driven tools themselves remain untested. [KNOWN: [Hill, ESEM 2026](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.84/LIPIcs.ESEM.2026.84.pdf)]
- **"Fixed" often isn't.** Researchers looked at 74 agent-written security pull requests. Only 15 of 55 claimed fixes held up as real repairs. When the warning was plausible, 15 of 18 fixes worked. The bigger problem was changing code for warnings that probably never applied. None of the 22 replies saying "fixed" pointed to a test or check. [KNOWN: [arXiv 2612.25697](https://arxiv.org/abs/2612.25697)] It's a small study, but the lesson is cheap to use. [INFERRED]
- **A rejected agent change isn't always a bad one.** Researchers read 717 cases by hand. Among the rejected ones, 35.7% were clear agent failures, 31.2% came from workflow constraints and 33.1% had no visible reason. [KNOWN: [arXiv 2605.22534](https://arxiv.org/abs/2605.22534)]
- **The harness is getting serious attention.** The harness is everything around the agent: rules, tools, tests, permissions and review. A 2026 concept paper describes it as how teams govern agents, but doesn't test that. [KNOWN: [arXiv 2609.00252](https://arxiv.org/abs/2609.00252)]

## Rules I would build by

These are recommendations drawn from the evidence above. [INFERRED]

1. **Ask for proof, not a promise.** An agent that says "fixed" must show a test that failed before and passes now, or an equal before-and-after check for things like settings. If a key or password leaked, revoke and replace it right away instead.
2. **Write acceptance checks before the code.** Keep the spec short and make each line something a machine can check.
3. **Question the warning first.** Before fixing a scanner result, show that it applies. Bad fixes to fake problems break things.
4. **Keep changes small enough to read.** If you can't explain the diff, don't merge it.

## Try it this week

Take one small app you own. Have an agent review it for security, then make it prove each finding with a failing test before it may fix anything. If it finds a live key or password, skip the test and replace the key first. Count how many findings were real. That number teaches you more than any survey.

## Not settled

- How much faster agents make a skilled developer. [UNKNOWN]
- Whether spec-driven tools reduce bugs. [UNKNOWN]
