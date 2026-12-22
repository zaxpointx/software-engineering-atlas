# Operating systems and kernels

The layer everything else trusts.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Linux kernel development process documentation](#linux-kernel-development-process-documentation) | intermediate | free | How the Linux kernel ships 13,000 changes per release through maintainers, email patches and a two-week merge window. |
| [seL4, the formally verified microkernel](#sel4-the-formally-verified-microkernel) | advanced | free | seL4 is an OS microkernel with machine-checked proofs from spec to binary, and a clear list of what the proofs assume. |

### Linux kernel development process documentation

`se-linux-kernel-process` | **Who:** Linux kernel community | **Level:** intermediate | **Cost:** free | **License:** GPL-2.0 (kernel); docs in tree | **Runs on your Mac or Linux laptop:** yes

**Topics:** open-source-process, code-review, kernel

- **What it is:** The kernel's own guide to how the project works: a release every two or three months, a merge window of about two weeks, then roughly weekly -rc releases [KNOWN]. The guide calls the kernel [one of the largest and most active free software projects](https://docs.kernel.org/process/1.Intro.html) [KNOWN].
- **What makes it hard:** During the merge window changes land at a rate approaching 1,000 per day, and a typical release has about 13,000 changesets [KNOWN]. Patches flow through a 'chain of trust' of subsystem maintainers and the linux-next integration tree, and are sent as plain-text email with a Signed-off-by line certifying the Developer's Certificate of Origin [KNOWN].
- **What you learn:** You learn how a project scales review and trust across thousands of developers, and habits like one logical change per patch and bisectable series [INFERRED].
- **Start here:** Read 2.Process.html and submitting-patches.html, then run scripts/checkpatch.pl and scripts/get_maintainer.pl on any file in a kernel checkout to see who owns it.
- **Activity:** 257k stars on the read-only GitHub mirror; last push 2026-12-19 (GitHub API for torvalds/linux, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://docs.kernel.org/process/2.Process.html>, <https://docs.kernel.org/process/development-process.html>, <https://docs.kernel.org/process/submitting-patches.html>, <https://github.com/torvalds/linux>

### seL4, the formally verified microkernel

`se-sel4` | **Who:** seL4 Foundation (LF Projects) | **Level:** advanced | **Cost:** free | **License:** GPL-2.0 (most kernel code); BSD-2-Clause (most user-level code) | **Runs on your Mac or Linux laptop:** partly

**Topics:** formal-verification, microkernel, capabilities | **Most students don't know this one**

- **What it is:** seL4 is a high-assurance, high-performance operating system microkernel with comprehensive formal verification [KNOWN]. Its proofs run from high-level specifications down to the C code, and on to the binary for [the configurations that support it](https://sel4.systems/Verification/proofs.html). They cover properties from functional correctness to absence of information leakage, though not timing channels [KNOWN].
- **What makes it hard:** Functional correctness proofs imply the absence of whole bug classes such as buffer overflows and memory leaks [KNOWN]. The project publishes [what the proofs assume](https://sel4.systems/Verification/assumptions.html) instead of prove: the assembly code, boot code, machine interface (such as caches), hardware and DMA behave correctly [KNOWN]. Stating those limits so openly is part of what makes the claim trustworthy [INFERRED]. Proving a real kernel correct is generally considered one of the hardest feats in software engineering [INFERRED].
- **What you learn:** You learn what a mathematical proof about code actually guarantees and, just as important, what it does not (the listed assumptions) [INFERRED]. A microkernel design also teaches capability-based security and keeping the trusted core tiny [INFERRED].
- **Start here:** Read the Verification page and write down, in your own words, each listed assumption and why a proof cannot cover it. Then skim the seL4 white paper linked from the site.
- **Activity:** 6.0k stars; last push 2026-12-14 (GitHub API for seL4/seL4, checked 2026-12-19).
- **See also:** [HACMS in the cyber projects atlas](https://github.com/zaxpointx/cyber-learning-atlas/blob/main/projects/formal-methods-and-secure-by-construction.md#darpa-hacms-and-sel4-the-helicopter-hackers-could-not-break) for seL4 defending a real helicopter.
- **Sources (opened 2026-12-19):** <https://sel4.systems/About/>, <https://sel4.systems/Verification/>, <https://github.com/seL4/seL4>. Opened 2026-12-22: the proofs and assumptions pages linked above
