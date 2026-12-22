# Compilers and languages

Programs that turn programs into programs, where one bug breaks everyone.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Crafting Interpreters (free online)](#crafting-interpreters-free-online) | intermediate | free | Free book that walks you through building a full language twice, in Java and then as a C bytecode VM. |
| [CompCert, the formally verified C compiler](#compcert-the-formally-verified-c-compiler) | advanced | free | CompCert is a C compiler whose optimizing and code-generating passes are proved correct by machine, runnable on Apple silicon. |

### Crafting Interpreters (free online)

`se-crafting-interpreters` | **Who:** Independent author (Google engineer) | **Level:** intermediate | **Cost:** free | **License:** MIT (code); CC BY-NC-ND 4.0 (text and images) | **Runs on your Mac or Linux laptop:** yes

**Topics:** interpreters, parsing, virtual-machines

- **What it is:** A free book that builds a full scripting language, Lox, twice: a tree-walk interpreter (jlox, Java) and a bytecode virtual machine (clox, C) [KNOWN].
- **What makes it hard:** It covers parsing, closures, classes, bytecode and garbage collection, with every line of code shown [KNOWN]. Many compiler books leave more of the code to you [INFERRED]. Teach Yourself CS recommends it for languages and compilers [KNOWN].
- **What you learn:** You finish with a working language you wrote yourself and a real understanding of how Python or JavaScript run your code [INFERRED].
- **Start here:** Read chapters 1 to 4 and build the scanner in any language you know.
- **Activity:** 11.2k stars; last push 2026-12-16 (GitHub API for munificent/craftinginterpreters, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://craftinginterpreters.com/>, <https://craftinginterpreters.com/contents.html>, <https://github.com/munificent/craftinginterpreters>, <https://craftinginterpreters.com/introduction.html> (opened 2026-12-22), <https://teachyourselfcs.com/> (opened 2026-12-22)

### CompCert, the formally verified C compiler

`se-compcert` | **Who:** INRIA and AbsInt | **Level:** advanced | **Cost:** free | **License:** INRIA Non-Commercial License Agreement; some files also under LGPL 2.1 or later | **Runs on your Mac or Linux laptop:** yes

**Topics:** verified-compiler, coq, c-language | **Most students don't know this one**

- **What it is:** CompCert is a compiler for almost all of ISO C 2011 that comes with a machine-checked proof that the generated code behaves as the source program's semantics say [KNOWN]. The proof covers about 90% of the compiler's algorithms, including all optimizations and code generation; some early simplification steps, plus assembling and linking, are not verified [KNOWN]. It targets ARM, PowerPC, RISC-V and x86, including AArch64 and macOS on Apple silicon [KNOWN].
- **What makes it hard:** Normal compilers can introduce bugs of their own; CompCert's proof rules that out for the parts it covers [KNOWN]. The proof is written in the Coq proof assistant, now renamed Rocq [KNOWN]. The release is not free software for commercial use: it is for evaluation, research, education and personal use [KNOWN].
- **What you learn:** You see how a compiler is split into many small passes, each proved to preserve meaning, which is a good mental model even for unverified compilers [INFERRED]. It also shows the gap between 'tested' and 'proved' [INFERRED].
- **Start here:** Read the compcert.org front page and the 'CompCert C' manual section on supported language, then compile one small C file with it on Linux or macOS and compare the assembly to gcc -O1.
- **Activity:** 2.3k stars; last push 2026-12-16 (GitHub API for AbsInt/CompCert, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://compcert.org/>, <https://github.com/AbsInt/CompCert>, <https://compcert.org/man/manual001.html> (opened 2026-12-22)
