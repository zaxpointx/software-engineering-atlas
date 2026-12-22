# Classic code to read

Small, famous code bases that teach by example.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [Git internals (Pro Git chapter 10)](#git-internals-pro-git-chapter-10) | beginner | free | Pro Git's internals chapter: build a commit by hand and see Git as a content-addressed object store. |
| [DOOM source code and the Game Engine Black Book](#doom-source-code-and-the-game-engine-black-book) | intermediate | freemium | Read the GPL DOOM engine with a 427-page guide to learn performance tricks from 1993 PCs. |
| [TeX and its doubling bug bounty](#tex-and-its-doubling-bug-bounty) | advanced | free | TeX's author pays $327.68 per bug found after decades of use, a lesson in finished, literate software. |

### Git internals (Pro Git chapter 10)

`se-git-internals` | **Who:** Git project and Pro Git authors | **Level:** beginner | **Cost:** free | **License:** CC BY-NC-SA 3.0 | **Runs on your Mac or Linux laptop:** yes

**Topics:** git, content-addressing, data-structures

- **What it is:** The free Pro Git book's chapter on how Git stores data: plumbing versus porcelain commands, the .git directory, objects, references, packfiles, the refspec, transfer protocols, data recovery and environment variables [KNOWN].
- **What makes it hard:** Git is a content-addressed object store with a version-control user interface on top, a very different design from what its daily commands suggest [INFERRED]. Copying the .git directory is nearly enough to back up a whole repository [KNOWN].
- **What you learn:** You learn hashing, immutable data structures and how a tiny core model gives a powerful tool, and you stop fearing Git [INFERRED].
- **Start here:** In an empty folder, make a commit using only plumbing commands (hash-object, update-index, write-tree, commit-tree) following section 10.2.
- **Sources (opened 2026-12-19):** <https://git-scm.com/book/en/v2/Git-Internals-Plumbing-and-Porcelain>, <https://github.com/progit/progit2>

### DOOM source code and the Game Engine Black Book

`se-doom-source` | **Who:** id Software (code); independent author (book) | **Level:** intermediate | **Cost:** freemium | **License:** GPL-2.0 (code) | **Runs on your Mac or Linux laptop:** partly

**Topics:** game-engines, performance, code-reading

- **What it is:** id Software released the DOOM engine source under GPL-2.0 (linuxdoom-1.10) [KNOWN]. A 427-page Game Engine Black Book explains the engine and the PC hardware of the era; its page links a PDF with a pay-what-you-want option [KNOWN].
- **What makes it hard:** DOOM made fast 3D-looking graphics on 1993 PCs with no GPU, using clever data structures (BSP trees) and fixed-point math [INFERRED]. The code is small enough for one person to read end to end [INFERRED].
- **What you learn:** You learn performance engineering under tight hardware limits and how a real game loop, renderer and network code fit together [INFERRED].
- **Start here:** Open linuxdoom-1.10 and trace the main game loop starting from d_main.c, keeping the Black Book's engine chapter beside you. Use a free source port such as Chocolate Doom with the shareware data to run it.
- **Activity:** 20.1k stars; last push 2024-05-24 (GitHub API for id-Software/DOOM, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://github.com/id-Software/DOOM>, <https://fabiensanglard.net/gebbdoom/>

### TeX and its doubling bug bounty

`se-tex-reward-checks` | **Who:** Stanford (TeX author) and TeX Users Group | **Level:** advanced | **Cost:** free | **License:** TeX's own terms (copy freely; a changed version may not be named tex.web) | **Runs on your Mac or Linux laptop:** yes

**Topics:** literate-programming, stability, bug-bounty | **Most students don't know this one**

- **What it is:** TeX is a typesetting program [KNOWN], and much of math and science publishing runs on it [INFERRED]. Its author pays reward checks from the 'Bank of San Serriffe' for bugs, currently $327.68 (0x$80.00) for a bug in TeX or METAFONT [KNOWN]. Reports go to tex-k@tug.org and are vetted by volunteers [KNOWN].
- **What makes it hard:** The reward famously doubled over the years as bugs became rarer, so today's high amount reflects confidence after decades of use [INFERRED]. TeX was written as a literate program, code and explanation woven into one document [INFERRED].
- **What you learn:** You learn what 'finished' software looks like and how literate programming makes code readable as a book [INFERRED].
- **Start here:** Read the rewards page, then read the first few sections of tex.web (as the typeset 'TeX: The Program' or the source in any TeX Live install) to see literate programming.
- **Sources (opened 2026-12-19):** <https://www-cs-faculty.stanford.edu/~knuth/abcde.html>, <https://mirrors.ctan.org/systems/knuth/dist/tex/tex.web> (opened 2026-12-22)
