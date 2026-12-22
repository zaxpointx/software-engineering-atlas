# Agent architecture teardown

How coding agents and national-lab science agents are actually built, taken apart piece by piece: the loop, the tools, memory, context management, sub-agents, sandboxing and evaluation.

Researched and written 2026-12-19. Agent products change monthly, so every product detail here is "as of 2026-12-19" unless a different source date is given. Every factual claim links to the source it came from, and every source is listed in [sources.md](sources.md).

How to read this guide:

- Plain sentences with a link are facts from the cited source.
- Paragraphs that start with **My read** are interpretation. They are reasoned from the sources but not stated by them.
- **Unknown** marks things the public sources do not say. Treat anything in those sections as open.
- Company blog posts and lab press releases are first-party claims. They are primary sources for what a team says it built, not independent proof that it works as described.

## Contents

1. [The one idea that explains everything: model plus harness](#1-the-one-idea-that-explains-everything-model-plus-harness)
2. [The agent loop](#2-the-agent-loop)
3. [Tool interfaces](#3-tool-interfaces)
4. [Memory](#4-memory)
5. [Context management](#5-context-management)
6. [Sub-agents and multi-agent setups](#6-sub-agents-and-multi-agent-setups)
7. [Sandboxing and permissions](#7-sandboxing-and-permissions)
8. [Evaluation: SWE-bench and what came after](#8-evaluation-swe-bench-and-what-came-after)
9. [National-lab science agents](#9-national-lab-science-agents)
10. [Side-by-side comparison](#10-side-by-side-comparison)
11. [What is not public](#11-what-is-not-public)
12. [Design lessons](#12-design-lessons)

---

## 1. The one idea that explains everything: model plus harness

An "agent" is not a special kind of model. Anthropic defines it as "the combination of an AI model and the software scaffolding around it," where the scaffolding builds prompts, parses the model's output into actions, and runs the loop that feeds results back in ([Anthropic, Jan 2025](https://www.anthropic.com/engineering/swe-bench-sonnet)). Claude Code's own docs use the same split: models reason, tools act, and Claude Code is "the layer around the model" that provides tools and manages context, which they call the agentic harness ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)).

Anthropic's evaluation guide makes the consequence explicit: evaluating "an agent" means evaluating the harness and the model together ([Anthropic, Jan 2026](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)).

A July 2026 preprint that read the source code of eleven coding harnesses (Claude Code, Codex CLI, Gemini CLI, Mistral Vibe, OpenHands, Aider, mini-SWE-agent, Hermes, Pi, OpenCode and OpenClaw) reached some useful conclusions ([Barbaste et al., arXiv 2609.00006](https://arxiv.org/abs/2609.00006)):

- None of the systems use vector embeddings for code retrieval. They rely on deterministic retrieval like grep and file reads.
- None of the runtimes import a general-purpose agent framework. They are hand-rolled loops.
- SKILL.md-style skills (9 of 11 systems) had slightly wider adoption than MCP (8 of 11).
- Behavioral policy is moving from prompt text into configuration.

That paper is an arXiv preprint, not peer reviewed, so treat its counts as one team's audit.

**My read:** this is the most important frame for a builder. The model is rented. The harness is what you actually design. Nearly every difference between Claude Code, OpenHands, SWE-agent and Devin lives in the harness: which tools exist, what goes into the context window, where code runs, and what counts as "done."

---

## 2. The agent loop

### The shared skeleton

Every system in this guide runs some version of the same loop:

1. Build a prompt from the task plus history.
2. Ask the model what to do next.
3. Parse its answer into an action (a tool call, a shell command, a code cell, or a message).
4. Execute the action in an environment.
5. Turn the result into an observation and append it to history.
6. Repeat until the model says it is done or a limit is hit.

The idea traces back to ReAct (Oct 2022), which had language models interleave reasoning traces with actions so that "reasoning traces help the model induce, track, and update action plans as well as handle exceptions," while actions pull in fresh information from outside ([Yao et al., arXiv 2210.03629](https://arxiv.org/abs/2210.03629)).

Anthropic draws a line between two shapes of system. **Workflows** run LLMs and tools through predefined code paths. **Agents** let the model direct its own process and tool use, check ground truth from the environment at each step, and stop on completion or a limit ([Anthropic, Dec 2024](https://www.anthropic.com/engineering/building-effective-agents)). The same post names five workflow patterns worth knowing: prompt chaining, routing, parallelization, orchestrator-workers and evaluator-optimizer, and advises using full agents only when simpler setups fall short ([Anthropic, Dec 2024](https://www.anthropic.com/engineering/building-effective-agents)).

### Claude Code

Claude Code describes its loop as three blended phases: gather context, take action, verify results ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)). Its worked example for "fix the failing tests" is: run the suite, read the error, search for the source files, read them, edit, run the tests again ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)).

Two details that matter in practice:

- The human is part of the loop. Pressing Esc cancels the running tool call. Typing a message while Claude works queues it, and Claude reads it as soon as the current tool calls finish, within the same turn ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)).
- Every message, tool use and result is written to a plaintext JSONL file under `~/.claude/projects/`, which is what makes resume, fork and rewind possible ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)).

### OpenHands

OpenHands (formerly OpenDevin, ICLR 2025) builds its loop around an **event stream**, "a chronological collection of past actions and observations" that includes user messages too ([Wang et al., arXiv 2407.16741v3](https://arxiv.org/html/2407.16741v3)). An agent is anything with a `step` function: it reads state, builds a prompt from history, parses the reply, and returns one action object such as `CmdRunAction` (bash), `IPythonRunCellAction` (Python in Jupyter), `BrowserInteractiveAction`, `AgentDelegateAction`, `MessageAction` or `AgentFinishAction` ([arXiv 2407.16741v3](https://arxiv.org/html/2407.16741v3)).

The 2025 rewrite, the OpenHands Software Agent SDK, made the log **event-sourced**: interactions are immutable events, `ConversationState` is "the only stateful component," and a conversation resumes by loading a base state file and replaying events ([Wang et al., arXiv 2511.03690v2](https://arxiv.org/html/2511.03690v2)). The paper reports sub-millisecond persist latency. Its text puts crash recovery under 20 ms, but its own table shows a 7.4 ms median, 14.9 ms at the 95th percentile and 32.1 ms at worst ([arXiv 2511.03690v2](https://arxiv.org/html/2511.03690v2)).

### SWE-agent and mini-swe-agent

SWE-agent (Princeton, 2024) has the model produce a thought and an action every turn, and malformed output triggers a retry prompt ([Yang et al., arXiv 2405.15793](https://arxiv.org/html/2405.15793)). Each benchmark instance had a $4 cost limit, and if a run exceeded it the edits made so far were submitted automatically ([arXiv 2405.15793](https://arxiv.org/html/2405.15793)).

Its successor, mini-swe-agent, is the clearest proof that the loop itself is small. The project says the agent class is "some 100 lines of python," uses only bash, skips the model's tool-calling API entirely, and keeps a completely linear message history ([mini-swe-agent README](https://github.com/SWE-agent/mini-swe-agent)). The current source adds a wrinkle: the stored history is still linear, but what gets sent to the model passes through a context manager that, per its config docstring, "compacts by default" ([`default.py`](https://raw.githubusercontent.com/SWE-agent/mini-swe-agent/main/src/minisweagent/agents/default.py), main branch as of 2026-12-19). It claims over 74% on SWE-bench Verified ([mini-swe-agent README](https://github.com/SWE-agent/mini-swe-agent)).

Reading its source shows the whole loop ([`default.py`](https://raw.githubusercontent.com/SWE-agent/mini-swe-agent/main/src/minisweagent/agents/default.py)):

- `run()` adds a system message and the task, then calls `step()` until the last message has role `"exit"`.
- `step()` is one line: `self.execute_actions(self.query())`.
- `query()` checks limits, calls the model on `self.context(self)` (the possibly compacted view of history) rather than the raw message list, adds cost, and appends the reply.
- `execute_actions()` runs each action through `self.env.execute(...)` and appends the outputs as observations.
- Limits are `step_limit`, `cost_limit` (default 3.0) and `wall_time_limit_seconds`, all checked before each model call.
- A `FormatError` puts the error back in history so the model can try again. Three in a row (the default `max_consecutive_format_errors`) ends the run with `RepeatedFormatError`.
- The trajectory is saved in a `finally` block after every iteration, so a crash does not lose the record up to that step.

### Devin

Cognition's launch post (March 2024) says Devin has a shell, a code editor and a browser inside a sandboxed compute environment, and uses long-term reasoning and planning ([Cognition, Mar 2024](https://cognition.com/blog/introducing-devin)). It gives no loop-level detail and says a more detailed technical report would follow ([Cognition, Mar 2024](https://cognition.com/blog/introducing-devin)). The report that followed focuses on evaluation method and results, not internals ([Cognition, Mar 2024](https://cognition.com/blog/swe-bench-technical-report)).

Cognition's public position on loop shape is clear, though: start with "a single-threaded linear agent" because its context stays continuous ([Cognition, Jun 2025](https://cognition.com/blog/dont-build-multi-agents)).

**My read:** the loop is a solved problem. mini-swe-agent's loop fits on one screen and still scores competitively. The interesting engineering is in what each step puts into the prompt and what the environment lets an action do.

---

## 3. Tool interfaces

### The agent-computer interface (ACI)

SWE-agent's core claim is that language model agents are a new kind of user and deserve interfaces designed for them, the way human engineers get IDEs. The authors call this the agent-computer interface ([Yang et al., arXiv 2405.15793](https://arxiv.org/abs/2405.15793)). With it they reported 12.5% pass@1 on full SWE-bench and 87.7% on HumanEvalFix, well above non-interactive models at the time ([arXiv 2405.15793](https://arxiv.org/abs/2405.15793)).

The ACI is small ([arXiv 2405.15793](https://arxiv.org/html/2405.15793)):

- A file viewer: `open`, `goto`, `scroll_up`, `scroll_down`, showing up to 100 lines with the path, total line count, and line numbers.
- Search: `search_file`, `search_dir`, `find_file`, each capped at 50 results. Bigger result sets are suppressed and the agent is told to search more specifically.
- Editing: `edit n:m` replaces a line range in one step, then shows the updated view.
- `submit` ends the episode and produces the patch.
- A linter guardrail: if a Python edit introduces a syntax or indentation error, flake8 catches it, the edit is reverted, and the agent sees the error, what the edit would have produced, and the original.
- Commands with no output return a fixed confirmation message, so the agent never stares at silence.

The ablations are the most useful numbers in this whole guide, because they show tool design moving results. On SWE-bench Lite with GPT-4 Turbo, the full system scored 18.0% ([arXiv 2405.15793](https://arxiv.org/html/2405.15793)):

| Change | Score |
| :- | :- |
| Full SWE-agent | 18.0% |
| No edit command | 10.3% |
| No linter guardrail | 15.0% |
| 30-line file window | 14.3% |
| Whole-file window | 12.7% |
| No search tool | 15.7% |
| Iterative search (step through results) | 12.0% |
| Full history instead of last five observations | 15.0% |

Notice that iterative search did worse than no search at all, because agents exhaustively stepped through results ([arXiv 2405.15793](https://arxiv.org/html/2405.15793)). A tool that invites bad habits is worse than no tool.

### Anthropic's edit tool and "poka-yoke" design

Anthropic's SWE-bench scaffold for Claude 3.5 Sonnet had exactly two tools: Bash and an edit tool with `view`, `create`, `str_replace`, `insert` and `undo_edit` ([Anthropic, Jan 2025](https://www.anthropic.com/engineering/swe-bench-sonnet)). `old_str` must match the file exactly, whitespace included, and if it is not unique in the file "the replacement will not be performed" ([Anthropic, Jan 2025](https://www.anthropic.com/engineering/swe-bench-sonnet)). With that scaffold the model scored 49% on SWE-bench Verified, up from a previous state of the art of 45% ([Anthropic, Jan 2025](https://www.anthropic.com/engineering/swe-bench-sonnet)).

The team said they spent more time optimizing tools than the overall prompt. One fix: the model made mistakes with relative paths after changing directory, so they required absolute paths, and after that the model "used this method flawlessly" ([Anthropic, Dec 2024](https://www.anthropic.com/engineering/building-effective-agents)). They call this "poka-yoke," a manufacturing term for designs that make mistakes hard to make ([Anthropic, Dec 2024](https://www.anthropic.com/engineering/building-effective-agents)).

Claude Code's `Edit` tool today keeps the same contract: `old_string` must appear exactly as written and exactly once, or Claude must supply more surrounding context or set `replace_all` ([Claude Code tools reference](https://code.claude.com/docs/en/tools-reference)).

### Claude Code's tool set

Claude Code groups its built-in tools into file operations, search, execution, web, and code intelligence ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)). The full list includes `Agent` (spawn a subagent), `Bash`, `Edit`, `Read`, `Write`, `LSP`, `Monitor` (stream a background command's output back to Claude), `NotebookEdit`, `Skill`, and plan-mode and worktree tools, among others ([Claude Code tools reference](https://code.claude.com/docs/en/tools-reference)). The reference also notes `Glob` and `Grep` are absent by default on macOS, Linux and WSL ([Claude Code tools reference](https://code.claude.com/docs/en/tools-reference)).

Custom tools come in through MCP servers. MCP tool definitions are deferred by default: only tool names and server instructions sit in context until Claude actually needs a tool, then the full schema is loaded through tool search ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)).

### Code as the action: CodeAct

OpenHands takes a different stance. Its default agent is based on CodeAct, where actions are executable code ([arXiv 2407.16741v3](https://arxiv.org/html/2407.16741v3)). The CodeAct paper (ICML 2024) argued that executable Python is a better "unified action space" than JSON or text action formats, and reported up to 20% higher success rates across 17 models ([Wang et al., arXiv 2402.01030](https://arxiv.org/abs/2402.01030)).

OpenHands still ships helpers, an "AgentSkills" Python library auto-imported into the IPython kernel with functions like `edit_file`, `scroll_up`, `parse_pdf` and `parse_image`. The rule for adding one is telling: only when the model cannot easily write the code itself, or when it must call an external model ([arXiv 2407.16741v3](https://arxiv.org/html/2407.16741v3)). In the newer SDK, MCP tools are first-class: their JSON Schemas are converted into action models ([arXiv 2511.03690v2](https://arxiv.org/html/2511.03690v2)).

mini-swe-agent is the extreme: bash only, no tool-calling API, and every action is an independent `subprocess.run` rather than a persistent shell ([mini-swe-agent README](https://github.com/SWE-agent/mini-swe-agent)).

### Tool design rules from Anthropic

Anthropic's tool-writing guide (Sept 2025) boils down to ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/writing-tools-for-agents)):

- Don't wrap every API endpoint. Build a few tools for high-value workflows, and merge multi-step operations (a `schedule_event` tool instead of separate list and create calls).
- Namespace related tools by service and resource.
- Return human-readable names rather than raw IDs like UUIDs. A `response_format` option (concise or detailed) lets the agent choose how much it gets back.
- Paginate, filter and truncate by default, and write error messages that tell the agent how to fix the call.
- Write descriptions like you are onboarding a new teammate, then measure and iterate with realistic tasks.

**My read:** there are two schools. One gives the model few, carefully guarded tools (SWE-agent's ACI, Anthropic's `str_replace`). The other gives it a general programming environment (CodeAct, mini-swe-agent's bash). Both work with strong models. The guarded-tool school wins when you need predictable, reviewable edits. The code-as-action school wins when tasks are open-ended and the model is strong enough to write its own helpers. The ablation table above is the evidence that guardrails like the linter and the 100-line window still pay off.

---

## 4. Memory

"Memory" here means anything that survives beyond one context window. The systems split it into three layers.

### Layer 1: instructions the human writes

Claude Code loads `CLAUDE.md` files at launch from a managed policy location, the user's home directory, and every directory from the working directory upward. Files in subdirectories load on demand when Claude touches files there ([Claude Code memory docs](https://code.claude.com/docs/en/memory)). It can read a repo's `AGENTS.md` in place of `CLAUDE.md` ([Claude Code memory docs](https://code.claude.com/docs/en/memory)). Files can import others with `@path`, up to four hops deep ([Claude Code memory docs](https://code.claude.com/docs/en/memory)). Path-scoped rules in `.claude/rules/` load only when Claude works on matching files ([Claude Code memory docs](https://code.claude.com/docs/en/memory)).

The docs are blunt that this is guidance, not enforcement: Claude treats these files "as context, not enforced configuration," recommends keeping each under 200 lines, and says to use a PreToolUse hook if something must be blocked regardless of what the model decides ([Claude Code memory docs](https://code.claude.com/docs/en/memory)).

Devin's equivalent was "Knowledge": short items with a required trigger description that Devin uses to recall them when its work is related. Items can be pinned to no repo (retrieved only when Devin judges them relevant), one repo, or all repos (always applied there) ([Devin docs](https://docs.devin.ai/product-guides/knowledge)). As of 2026-12-19 that page marks Knowledge as deprecated and migrating to Skills in Plugins ([Devin docs](https://docs.devin.ai/product-guides/knowledge)). Devin's environment blueprints also have a `knowledge` section of lint, test and build commands that is loaded into context at session start for the repo being worked on ([Devin blueprint docs](https://docs.devin.ai/onboard-devin/environment/blueprints)).

### Layer 2: notes the agent writes for itself

Claude Code's auto memory has Claude save notes of four types: `user`, `feedback`, `project` and `reference`. It skips anything derivable from the code or already in CLAUDE.md ([Claude Code memory docs](https://code.claude.com/docs/en/memory)). Notes live in `~/.claude/projects/<project>/memory/`, shared across worktrees of a repo, and the first 200 lines or 25 KB of `MEMORY.md` load at session start ([Claude Code memory docs](https://code.claude.com/docs/en/memory)).

Anthropic describes this as "structured note-taking," with the example of Claude playing Pokémon and tracking progress across thousands of game steps through notes outside the context window ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)). Devin auto-suggests new Knowledge items based on chat feedback, which a human can accept, edit or dismiss ([Devin docs](https://docs.devin.ai/product-guides/knowledge)).

There is a warning from Cognition here. When rebuilding Devin for Claude Sonnet 4.5 (Sept 2025), they found the model wrote its own notes files like `SUMMARY.md` unprompted, more often as context filled. When they relied on the model's own notes without their compaction and summarization systems, the summaries were not comprehensive enough: the model sometimes paraphrased the task and left out important details, and performance degraded ([Cognition, Sep 2025](https://cognition.com/blog/devin-sonnet-4-5-lessons-and-challenges)).

### Layer 3: the full record

Claude Code's JSONL transcripts ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)), OpenHands' event-sourced log ([arXiv 2511.03690v2](https://arxiv.org/html/2511.03690v2)) and mini-swe-agent's per-step trajectory save ([`default.py`](https://raw.githubusercontent.com/SWE-agent/mini-swe-agent/main/src/minisweagent/agents/default.py)) are all complete records. The model does not see them directly. They exist for resume, replay, debugging and evaluation.

On the science side, Argonne's Academy framework stores agent state as Python class attributes, offers a State API to save and restore it to disk, and leaves checkpointing to the application ([Kamatar et al., arXiv 2505.05428v3](https://arxiv.org/html/2505.05428v3)).

**My read:** keep the three layers separate. Human-written rules should be short and stable. Agent-written notes are useful but lossy, and Cognition's experience says not to trust them as the only record. The full log is your ground truth and your eval dataset.

---

## 5. Context management

### Why it matters

Anthropic's context-engineering post (Sept 2025) names the problem: **context rot**. As the window fills, recall accuracy drops, across all models, though some degrade more gently ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)). They frame context as an "attention budget" and say the goal is the smallest set of high-signal tokens that gets the job done ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).

SWE-agent measured the same thing years earlier: keeping full history scored 15.0% versus 18.0% for collapsing all but the last five observations to a single line each ([arXiv 2405.15793](https://arxiv.org/html/2405.15793)). More context made the agent worse.

### The techniques, with who uses them

**Just-in-time retrieval.** Instead of preloading files, keep lightweight references (paths, queries, links) and load content with tools when needed. Claude Code does a hybrid: CLAUDE.md up front, glob and grep for everything else ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)). Deferred MCP tool schemas and skills whose full content loads only when used follow the same idea ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)).

**Observation collapsing.** SWE-agent's last-five rule ([arXiv 2405.15793](https://arxiv.org/html/2405.15793)). Anthropic calls clearing old tool results one of the "safest lightest touch forms" of compaction ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).

**Compaction.** Near the limit, summarize the conversation and start a fresh window with the summary ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)). Claude Code does this automatically. The summary keeps requests and key code, but detailed early instructions can be lost, so persistent rules belong in CLAUDE.md. You can steer it with `/compact focus on ...` or a "Compact Instructions" section ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)). If a single huge output refills the window right after each summary, Claude Code stops after a few attempts and shows a thrashing error rather than looping ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)).

**Condensers over an immutable log.** OpenHands' condenser drops events and replaces them with summaries, but stores each condensation as a `CondensationEvent` applied before the prompt is built, so the full log stays intact. The paper says its default `LLMSummarizingCondenser` cut API costs up to 2x with no performance loss ([arXiv 2511.03690v2](https://arxiv.org/html/2511.03690v2)).

**Dedicated compression models.** Cognition suggests a separate model that compresses history into key details, events and decisions, says this is hard to get right, and says they fine-tuned smaller models for it ([Cognition, Jun 2025](https://cognition.com/blog/dont-build-multi-agents)).

**Isolation through sub-agents.** Run noisy work in a separate window and return only a summary. Anthropic cites returns of roughly 1,000 to 2,000 tokens ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)). Section 6 covers this.

### A weird new failure: context anxiety

Cognition found Claude Sonnet 4.5 knows its own window size and, near the limit, summarized early and took shortcuts even with room left. Their workarounds were repeated reminders at the start and end of the prompt, and enabling the 1M-token beta while capping actual use at 200k, which made the model behave normally ([Cognition, Sep 2025](https://cognition.com/blog/devin-sonnet-4-5-lessons-and-challenges)). They also noted parallel tool calls burn context faster, which feeds the anxiety ([Cognition, Sep 2025](https://cognition.com/blog/devin-sonnet-4-5-lessons-and-challenges)).

**My read:** context management is where most of the real harness engineering now happens. A concrete way to think about it: you are packing a backpack for a hike that keeps getting longer. You can carry less (just-in-time retrieval), throw out wrappers as you go (observation collapsing), rewrite your map into a smaller one (compaction), or send a friend ahead to scout and just tell you what they saw (sub-agents). Good harnesses do all four, and keep a full copy of the trip log at base camp (the event log) in case the summary dropped something.

---

## 6. Sub-agents and multi-agent setups

### Claude Code subagents

A Claude Code subagent runs in its own context window with its own system prompt, tool access and permission rules, and Claude picks one based on its `description` field ([Claude Code subagent docs](https://code.claude.com/docs/en/sub-agents)). The main reason to use one is context management: verbose work stays inside the subagent and only its final report returns ([Claude Code subagent docs](https://code.claude.com/docs/en/sub-agents)).

Built-ins include **Explore** (fast codebase search; no Edit, Write or NotebookEdit, though it keeps Bash and MCP tools), **Plan** (same tool limits, used in plan mode), and **general-purpose** (every tool available to subagents). Explore and Plan start without CLAUDE.md and the git status snapshot to stay fast and cheap ([Claude Code subagent docs](https://code.claude.com/docs/en/sub-agents)).

Custom subagents are Markdown files with YAML frontmatter where only `name` and `description` are required. Optional fields include `tools`, `disallowedTools`, `model`, `permissionMode`, `skills`, `mcpServers`, `hooks`, `memory`, `maxTurns`, `isolation: worktree` and `background` ([Claude Code subagent docs](https://code.claude.com/docs/en/sub-agents)).

Subagents can spawn subagents up to three layers below the main conversation by default, and at the limit the `Agent` tool is withheld from every subagent except a fork ([Claude Code subagent docs](https://code.claude.com/docs/en/sub-agents)). A **fork** is a subagent that inherits the parent's full conversation and exact tool pool instead of starting fresh ([Claude Code subagent docs](https://code.claude.com/docs/en/sub-agents)). Claude Code also scans subagent reports for instruction-like text before Claude reads them ([Claude Code subagent docs](https://code.claude.com/docs/en/sub-agents)), a defense against one agent's output steering another.

### OpenHands delegation

The original OpenHands let the generalist CodeActAgent hand web-browsing subtasks to a specialized BrowsingAgent via `AgentDelegateAction` ([arXiv 2407.16741v3](https://arxiv.org/html/2407.16741v3)). In the SDK, a delegation tool spawns sub-agents as independent conversations that inherit the parent's model config and workspace, run in blocking parallel mode, and are built purely as a tool on top of the core ([arXiv 2511.03690v2](https://arxiv.org/html/2511.03690v2)).

### Devin's subagents and Cognition's arguments

Devin's CLI has `subagent_explore` (read-only research) and `subagent_general` (can change code). Each has its own conversation chain and context window, and by default only the root agent can spawn subagents ([Devin CLI docs](https://docs.devin.ai/cli/subagents)). Background subagents run in parallel, and any tool not already approved is automatically denied for them ([Devin CLI docs](https://docs.devin.ai/cli/subagents)).

Cognition has written the most-cited argument against naive multi-agent design. "Don't Build Multi-Agents" (June 2025) gives two principles: share full agent traces, not just messages, and remember that "actions carry implicit decisions, and conflicting decisions carry bad results" ([Cognition, Jun 2025](https://cognition.com/blog/dont-build-multi-agents)). The example: split "build Flappy Bird" into a background agent and a bird agent, and you get a Super Mario background with a bird that matches neither ([Cognition, Jun 2025](https://cognition.com/blog/dont-build-multi-agents)).

Their April 2026 follow-up reports what has actually worked for them ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)):

- Read-only subagents for search (Devin calls a DeepWiki subagent for codebase context). These "mostly resemble tool calls."
- Clean-context review: a separate review agent with no shared history checks the coder's diff. They report Devin Review finds about 2 bugs per PR, roughly 58% severe.
- Escalation to a smarter model ("Smart Friend"). It works today when both models are strong. With a weaker primary model, which has to judge when it is at its limits, it is still an open problem that Cognition thinks needs training to fix.
- Manager-worker delegation is live but still rough: managers get overly prescriptive and children assume shared state.
- Parallel-writer swarms and unstructured agent networks mostly do not work.

Their summary: keep writes single-threaded and use extra agents to add intelligence, not actions ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)).

### Anthropic's research system (the counterexample)

Anthropic's Research feature is orchestrator-worker: a lead agent plans, spawns parallel search subagents, synthesizes, then a separate CitationAgent attributes claims ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)). With Claude Opus 4 as lead and Sonnet 4 subagents, it beat single-agent Opus 4 by 90.2% on their internal research eval ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)). On BrowseComp, token usage alone explained about 80% of performance variance ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)). The catch: multi-agent runs used roughly 15x the tokens of chat, and Anthropic says most coding work, with fewer parallel subtasks and heavy shared context, is a weaker fit ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)). The lead saves its plan to memory because context beyond 200,000 tokens gets truncated ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).

**My read:** Cognition and Anthropic are not actually disagreeing. Both say parallel agents help when the subtasks are independent reads (research, search, review) and hurt when they are coupled writes (code that has to fit together). Research is wide and shallow. A code change is narrow and deep. Pick the shape that matches.

---

## 7. Sandboxing and permissions

There are two separate questions: where does code run (sandboxing), and what is the agent allowed to do without asking (permissions).

### Where code runs

**OpenHands** runs each session in its own Docker container. Inside is an action execution API server that receives actions and returns observations, hosting a bash shell, a Jupyter IPython kernel, and a Chromium browser driven by Playwright with BrowserGym actions. The workspace is mounted in, and users can supply any Docker image ([arXiv 2407.16741v3](https://arxiv.org/html/2407.16741v3)). The SDK makes the location swappable: `LocalWorkspace`, `DockerWorkspace`, or `RemoteWorkspace` over HTTP, with agent code unchanged ([arXiv 2511.03690v2](https://arxiv.org/html/2511.03690v2)). Removing V0's inter-pod communication was the main reason V1 cut system-attributable failures by 61% (78.0 to 30.0 errors per 1,000 conversations) in a 15-day rollout ([arXiv 2511.03690v2](https://arxiv.org/html/2511.03690v2)).

**Devin** boots every session from a snapshot, "a frozen, bootable image of the environment" (elsewhere the docs call it a VM image), built from YAML blueprints (initialize, maintenance, knowledge, post-build). Each session gets a fresh copy and "session changes don't persist back to the snapshot" ([Devin blueprint docs](https://docs.devin.ai/onboard-devin/environment/blueprints)). Builds rerun about every 24 hours ([Devin blueprint docs](https://docs.devin.ai/onboard-devin/environment/blueprints)).

**Claude Code** runs locally by default, or in the cloud (Anthropic-managed VMs or self-hosted environments an organization runs), or on your own machine controlled from a browser through Remote Control ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)). Its optional Bash sandbox uses Linux bubblewrap and macOS seatbelt at the OS level, including for child processes, and routes network traffic through a proxy outside the sandbox that limits domains ([Anthropic, Oct 2025](https://www.anthropic.com/engineering/claude-code-sandboxing)). Anthropic reported this cut permission prompts by 84% internally ([Anthropic, Oct 2025](https://www.anthropic.com/engineering/claude-code-sandboxing)). In the cloud version, git credentials and signing keys stay outside the sandbox, and a proxy checks a scoped credential and the request (for example, pushing only to the configured branch) before attaching the real token ([Anthropic, Oct 2025](https://www.anthropic.com/engineering/claude-code-sandboxing)).

An important caveat from Claude Code's current docs: Bash sandboxing "isn't a security boundary." Someone who controls what commands Claude runs, say through a malicious repo, can get around it, for example by having Claude rerun a command outside the sandbox. For real isolation they recommend a container or VM ([Claude Code sandboxing docs](https://code.claude.com/docs/en/sandboxing)). The sandbox also only covers shell commands and the programs they start. Built-in Read, Edit and Write run outside it and are governed by permission rules instead, and command hooks and local MCP servers run outside it with the same access you have ([Claude Code sandboxing docs](https://code.claude.com/docs/en/sandboxing)).

**mini-swe-agent** gets isolation almost for free: every action is a fresh `subprocess.run`, which the project says makes sandboxing and scaling simpler ([mini-swe-agent README](https://github.com/SWE-agent/mini-swe-agent)).

### What the agent may do

**Claude Code** has permission modes: Auto (a classifier reviews most actions in the background and blocks risky ones), Manual (asks before edits and shell commands), Accept edits, and Plan ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)). Rules are evaluated deny, then ask, then allow, and the first match wins regardless of specificity, so an allow rule can never carve an exception out of a deny rule ([Claude Code permissions docs](https://code.claude.com/docs/en/permissions)). Hooks add programmable checks: a `PreToolUse` hook that exits with code 2 blocks the call and sends its stderr to Claude as the reason ([Claude Code hooks docs](https://code.claude.com/docs/en/hooks)). A hook's "allow" does not override a deny rule ([Claude Code permissions docs](https://code.claude.com/docs/en/permissions)). Checkpoints let you rewind file edits, but actions on remote systems like databases or deployments cannot be checkpointed ([Claude Code docs](https://code.claude.com/docs/en/how-claude-code-works)).

**OpenHands SDK** has a `SecurityAnalyzer` that rates each tool call low, medium, high or unknown risk, and a `ConfirmationPolicy` that decides whether to pause in a `WAITING_FOR_CONFIRMATION` state. The built-in `ConfirmRisky` policy blocks above a threshold, high by default ([arXiv 2511.03690v2](https://arxiv.org/html/2511.03690v2)).

**Devin CLI** auto-denies any unapproved tool call made by a background subagent ([Devin CLI docs](https://docs.devin.ai/cli/subagents)).

**My read:** there is a clear ladder of safety, and serious systems use more than one rung. Weakest to strongest: instructions in a prompt file, permission rules, programmable hooks, OS-level sandbox, a throwaway container or VM, and finally keeping credentials physically outside the box the agent runs in. Claude Code's own docs telling you its Bash sandbox is not a security boundary is the honest version of this: only the last two rungs hold up against a hostile repo.

---

## 8. Evaluation: SWE-bench and what came after

### SWE-bench

SWE-bench (Oct 2023, ICLR 2024) has 2,294 tasks drawn from real GitHub issues and their corresponding pull requests across 12 popular Python repos. The model gets the codebase and the issue text and must edit the code so the hidden tests pass ([Jimenez et al., arXiv 2310.06770](https://arxiv.org/abs/2310.06770)). At launch the best model, Claude 2, resolved 1.96% ([arXiv 2310.06770](https://arxiv.org/abs/2310.06770)).

A concrete picture: a task might be a Django bug report. The agent gets the Django repo at the commit before the fix and the issue text. After it finishes, its patch is applied along with the tests from the real fix, and the task counts as solved only if those tests pass (this is the procedure Cognition describes in its [report](https://cognition.com/blog/swe-bench-technical-report)).

Cognition's Devin report shows how evaluation details matter. They ran a random 570-issue subset (25%), gave only the issue text, capped runs at 45 minutes, trimmed git history to the base commit, and removed the git remote to reduce leakage. Devin solved 79 of 570, or 13.86% ([Cognition, Mar 2024](https://cognition.com/blog/swe-bench-technical-report)). When also given the final tests, it reached 23% on 100 sampled tasks, which they flagged as not comparable ([Cognition, Mar 2024](https://cognition.com/blog/swe-bench-technical-report)).

### SWE-bench Verified

OpenAI and the SWE-bench authors released SWE-bench Verified in August 2024: 500 tasks screened by 93 developers from 1,699 samples. 38.3% had underspecified problem statements and 61.1% had tests that might reject valid solutions, and 68.3% were filtered out overall. They also shipped a containerized Docker harness ([OpenAI, Aug 2024](https://openai.com/index/introducing-swe-bench-verified/)).

Scores climbed fast: 33.2% for GPT-4o with the Agentless scaffold at launch ([OpenAI, Aug 2024](https://openai.com/index/introducing-swe-bench-verified/)), 49% for Claude 3.5 Sonnet in January 2025 ([Anthropic, Jan 2025](https://www.anthropic.com/engineering/swe-bench-sonnet)), 72.8% for OpenHands SDK with Claude Sonnet 4.5 ([arXiv 2511.03690v2](https://arxiv.org/html/2511.03690v2)), and over 74% claimed for mini-swe-agent ([mini-swe-agent README](https://github.com/SWE-agent/mini-swe-agent)).

### Why Verified stopped being trusted

On 2026-02-23 OpenAI said it no longer evaluates on SWE-bench Verified ([OpenAI, Feb 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)):

- They audited 138 tasks that o3 did not consistently solve across 64 runs. 59.4% had material flaws in the tests, the problem description, or both.
- 35.5% had tests enforcing specific implementation details, and 18.8% tested functionality the issue never asked for.
- Frontier models could reproduce the original human fix or verbatim details for some tasks, which suggests they saw the problems in training.
- They recommend SWE-bench Pro instead.

SWE-bench Pro (Deng et al., Sept 2025, revised Nov 2025) has 1,865 tasks from 41 actively maintained repos, split into a public set (11 repos), a held-out set (12 repos) and a commercial set (18 proprietary repos), and calls itself a "contamination-resistant testbed" ([Deng et al., arXiv 2509.16941](https://arxiv.org/abs/2509.16941)).

### Beyond issue fixing

Terminal-Bench 2.0 (Jan 2026 preprint) has 89 command-line tasks, each with its own environment, a human-written solution and tests. Frontier models and agents scored under 65% at publication ([Merrill et al., arXiv 2601.11868](https://arxiv.org/abs/2601.11868)). OpenHands' original paper evaluated across 15 benchmarks spanning software engineering, web browsing and more ([arXiv 2407.16741](https://arxiv.org/abs/2407.16741)).

### How to build your own evals

Anthropic's evaluation guide (Jan 2026) gives a vocabulary worth adopting ([Anthropic, Jan 2026](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)):

- **Task**: one test with inputs and success criteria. **Trial**: one attempt. **Grader**: logic that scores it. **Transcript**: the full record. **Outcome**: the final state of the environment.
- Graders can be code-based (fast, objective, brittle), model-based (flexible, needs calibration), or human (gold standard, slow).
- **pass@k** is the chance at least one of k tries succeeds. **pass^k** is the chance all k succeed. At 75% per trial, pass^3 is about 42%. Use pass^k when users need consistency.
- Capability evals start low and give you something to climb. Regression evals should sit near 100%.
- Start with "20-50 simple tasks drawn from real failures," and read transcripts, because that is the only way to know if your graders are right.

**My read:** the SWE-bench story is a full cycle every builder should learn from. A benchmark is built from public data, gets cleaned up, becomes the number everyone optimizes, then gets saturated and contaminated, and the field moves to held-out and private sets. The most durable eval you can have is one built from your own real failures that never touches the internet.

---

## 9. National-lab science agents

Lab agents are built for a different world than coding agents. The "environment" is a supercomputer, a beamline or a robot, not a repo. Runs last hours or days. Data is huge. Facilities sit in different security domains. Here is what is public as of 2026-12-19.

### The DOE frame: the Genesis Mission

The Genesis Mission was launched by executive order on 2025-11-24, led by DOE's Under Secretary for Science, to build an "integrated discovery platform" linking supercomputers, AI, quantum systems and instruments across all 17 national labs, with a goal of doubling the productivity of American science within a decade ([PNNL, Nov 2025](https://www.pnnl.gov/news-media/energy-department-launches-genesis-mission)).

DOE's infrastructure team fact sheet (file dated April 2026) describes the American Science and Security Platform as including "a composable software infrastructure for secure, scalable, multi-agent workflows on open and classified systems." Its deliverables include hosting frontier models while "serving trillions of tokens per minute," letting science teams "develop and deploy specialized agents" for multi-scale agentic workflows, and "sustaining hundreds of agents performing lengthy scientific tasks" ([DOE infrastructure fact sheet](https://www.energy.gov/documents/infrastructure-team-fact-sheet)). These are stated goals, not reported results.

On 2026-10-15 DOE released Genesis Agent Skills, a free public package of "instructions, workflows, and resources" meant to help researchers use what DOE calls "Super Intelligence (SI) coding tools" more effectively. It is hosted on gitlab.osti.gov and covers SI safety, agent evaluation and monitoring, data governance, scientific workflows and multi-agent systems. DOE calls it the first set of resources from its ModCon effort and "the first building block of the Genesis Mission's shared research infrastructure," and says it complements existing skill libraries focused on coding ([DOE, Oct 2026](https://www.energy.gov/node/4860723)).

**My read:** skills for coding agents being the first building block of Genesis shared infrastructure is a strong signal. DOE is not building its own Claude Code. It is packaging lab know-how in the same format the commercial harnesses already load (see the SKILL.md adoption numbers in section 1). That is unverified inference from the release language, since the DOE page does not name the format.

### Argonne: Academy, a framework built for federated science

Academy (Argonne and University of Chicago, to appear at IPDPS '26) exists because, in the authors' words, existing agent frameworks were not designed for federated research infrastructure, and workflow tools like Globus Compute cannot natively support long-running, stateful agents ([Kamatar et al., arXiv 2505.05428](https://arxiv.org/abs/2505.05428)).

Its design ([arXiv 2505.05428v3](https://arxiv.org/html/2505.05428v3)):

- **Actor model.** An agent is a Python class. State is attributes. `@action` methods are callable remotely. `@loop` methods run autonomous behavior concurrently.
- **Handles and mailboxes.** A client calls a handle like a local method, which sends a message to the agent's mailbox. Mailboxes hold messages even when the agent is offline.
- **Executors.** Agents launch via Thread, Process, Parsl or Globus Compute, so the same agent can run on a laptop or an HPC node.
- **Exchanges.** In-memory for tests, a Hybrid Exchange for one HPC site (direct TCP with Redis fallback), and a Cloud Exchange for multi-site deployments using REST over Redis, Globus Auth and TLS.
- **Big data by reference.** ProxyStore passes large payloads as references (via RDMA, Globus Transfer or peer-to-peer UDP). For 100 MB payloads inside one site, pass-by-reference cut latency 91.2%.

Case studies include a six-agent materials discovery run spanning Chameleon Cloud, Aurora and Polaris, and a simulated decentralized-learning run with more than 1,500 agents on Aurora ([arXiv 2505.05428v3](https://arxiv.org/html/2505.05428v3)). Note that several case studies are agents in the actor sense (long-lived stateful processes), not LLMs. The information-extraction pipeline does use LLMs (Mistral-7B and Llama-3-70B) ([arXiv 2505.05428v3](https://arxiv.org/html/2505.05428v3)).

A companion perspective by three of the same authors argues that as experiments speed up, human decisions like setting objectives, generating hypotheses and designing experiments become the bottleneck, and cooperative agents are needed to take on more of that work ([Pauloski, Chard, Foster, arXiv 2510.13081](https://arxiv.org/abs/2510.13081)).

### Argonne: LLM agents orchestrating Aurora

An April 2026 Argonne preprint describes a planner-executor multi-agent system for high-throughput screening on Aurora. A planning agent partitions the workload, parallel executor agents each connect to a shared MCP server, and that MCP server runs tasks through the Parsl workflow engine. They used the open-weight gpt-oss-120b to screen the CoRE MOF database for atmospheric water harvesting ([Pham et al., arXiv 2604.07681](https://arxiv.org/abs/2604.07681)). The abstract reports low orchestration overhead and high task completion, but specific numbers were not in the abstract I read ([arXiv 2604.07681](https://arxiv.org/abs/2604.07681)).

Argonne's Polybot is an AI-driven, automated materials lab in the Center for Nanoscale Materials where a robot runs experiments "based on AI-driven decisions" about which conditions to test, and it has been used to optimize electronic polymer thin films for higher conductivity and fewer coating defects at the same time ([UChicago News, Mar 2025](https://news.uchicago.edu/story/ai-driven-autonomous-lab-argonne-transforms-materials-discovery)).

### ORNL: co-scientist plus compute agent

An ORNL preprint (June 2026) describes an agentic framework at the Advanced Plant Phenotyping Laboratory with two agents in separate security and resource domains: a conversational **Co-Scientist Agent** that turns a scientist's natural-language question into a structured analysis plan, and a headless **Compute Agent** that dispatches Vision Transformer segmentation and trait extraction jobs on Frontier. They talk over a token-authenticated streaming channel with end-to-end provenance capture ([Souza et al., arXiv 2606.31831](https://arxiv.org/abs/2606.31831)). The abstract does not name the LLM and gives no quantitative results, only a claim that a days-to-weeks analysis process becomes an interactive loop where the agents recommend next analyses and answer follow-ups in seconds ([arXiv 2606.31831](https://arxiv.org/abs/2606.31831)). In ORNL's expo coverage, a co-author describes the lab's agents as "collapsing week-long detection cycles into sub-minute autonomous responses" while keeping "scientists on the loop where it matters most" ([ORNL, Jun 2026](https://www.ornl.gov/news/ornl-researchers-showcase-ai-driven-science-national-expo)). That is a first-party description, not a measured result in the paper.

An ORNL article dated 2026-08-06 describes an autonomous experiment by ORNL and UT Knoxville researchers at Cornell's CHESS synchrotron, mapping residual strain in a 3D-printed metal part. A program called DIAL (Distributed INTERSECT Active Learning) read data as it streamed in and picked the next measurement, linked to ORNL's INTERSECT infrastructure through the National Science Data Fabric. "We started the experiment and then sat back and let the AI drive," said an ORNL research software engineer ([ORNL, Aug 2026](https://www.ornl.gov/news/ai-powers-self-driving-science)). The article does not name the AI model type or report metrics ([ORNL, Aug 2026](https://www.ornl.gov/news/ai-powers-self-driving-science)).

ORNL researchers also published "Toward Agentic HPC: Serving and Evaluating LLM-Powered Agents for Scientific Applications On Leadership-Class Platforms" in the ISC High Performance 2026 proceedings (June 2026) ([ORNL publication record](https://www.ornl.gov/publications/toward-agentic-hpc-serving-and-evaluating-llm-powered-agents-for-scientific-applications-on-leadership-class-platforms)). The record page gives authors, venue and DOI but no abstract, so its findings are not covered here.

### How lab agents differ from coding agents

**My read**, comparing the sources above:

- **The loop is slower and physical.** A coding agent's "run tests" takes seconds. A lab agent's action might be a beamline measurement or a Frontier job. That is why Academy uses mailboxes that survive offline agents and why the ORNL system splits a chatty co-scientist from a headless compute agent.
- **Security domains are part of the architecture.** The ORNL design puts its two agents in separate domains on purpose. DOE's platform has to span open and classified systems. Coding agents worry about a malicious repo; lab agents also worry about crossing facility boundaries.
- **The tools are workflow engines.** Argonne wires its executor agents through MCP into Parsl. Coding agents call bash. Same pattern (a standard tool protocol in front of an execution engine), different engine.
- **Many "agents" are not LLMs.** Polybot and DIAL are AI-driven loops that choose the next experiment (DIAL is named for active learning), and neither source says an LLM is involved. The LLM, when present, sits on top as planner or interface.
- **Evaluation is the weakest part.** None of the lab sources I read report a shared benchmark comparable to SWE-bench. Results are case studies and press releases.

---

## 10. Side-by-side comparison

Every cell summarizes sources cited in sections 2 to 9. "Not public" means I found no primary source.

| | Claude Code | OpenHands | SWE-agent / mini | Devin | Lab agents (Argonne, ORNL) |
| :- | :- | :- | :- | :- | :- |
| Loop | Gather, act, verify; human can interrupt | `step()` over an event stream; event-sourced in SDK | Thought + action per turn; mini is ~100 lines | Single-threaded linear by philosophy; internals not public | Actors with `@loop` (Academy); planner-executor over MCP |
| Actions | Typed tools (Bash, Edit, Read, Agent, MCP) | Code as action (CodeAct): bash, Python, browser | Custom ACI commands; mini is bash only | Shell, editor, browser | Workflow engine tasks (Parsl, Globus Compute), instruments |
| Memory | CLAUDE.md / AGENTS.md, auto memory, JSONL logs | Immutable event log + state file | Trajectory files | Knowledge (moving to Skills), blueprint `knowledge` | Agent state attributes + State API; provenance capture (ORNL) |
| Context | Auto-compaction, deferred tools, skills on demand, subagents | Condenser with `CondensationEvent`s | SWE-agent collapses all but last 5 observations; mini compacts by default in current source | Own compaction; custom compression models | Not public in detail |
| Sub-agents | Explore, Plan, general-purpose; nesting to depth 3; forks | Delegation tool, blocking parallel | None in core design | Explore and general; root-only spawn | Planner + executors; co-scientist + compute agent |
| Sandbox | Local, cloud VM; OS-level Bash sandbox (not a security boundary); creds outside in cloud | Docker per session; local/docker/remote workspaces | Linux shell environment; mini uses independent subprocesses | Fresh VM per session from snapshot | Separate security domains; Globus Auth, TLS |
| Safety gate | deny > ask > allow rules, hooks, Auto classifier | SecurityAnalyzer + ConfirmationPolicy | Linter guardrail on edits | Background subagents auto-deny unapproved tools | Human "on the loop" |
| Public eval | Not reported for Claude Code itself; Anthropic reports model scores on its own minimal scaffold | SWE-bench Verified 72.8% (Sonnet 4.5) | SWE-bench, HumanEvalFix; mini >74% Verified claim | SWE-bench 13.86% (2024) | Case studies; no shared benchmark found |

---

## 11. What is not public

**Unknown** as of 2026-12-19, based on the sources I could open:

- **Devin's internals.** Cognition has published philosophy, evaluation methodology and product docs, but not its loop, prompt structure or how its compression models work. A Latent Space interview reportedly covers a "brain and machine" separation, but I only found that in secondary summaries and did not use it.
- **Claude Code's exact compaction prompt and the Auto-mode classifier's design.** The docs describe behavior, not internals.
- **Whether context anxiety appears in newer models.** Cognition's observation was about Claude Sonnet 4.5 in September 2025.
- **SWE-bench Pro's grading reliability.** A secondary report mentions a May 2026 audit claiming Pro mis-graded about a third of trials. I did not find or read the primary audit, so I am not treating it as fact.
- **Lab agent details.** Which LLMs the ORNL agents use, how DIAL chooses measurements, and what "Toward Agentic HPC" found. Several anl.gov and alcf.anl.gov pages returned access errors when I tried to read them, including Argonne's autonomous discovery overview, its AuroraGPT page and an ALCF cancer-workflow story, so Argonne coverage leans on arXiv.
- **Whether the Genesis platform's "hundreds of agents" goal is met.** The fact sheet states goals. I found no reported results.
- **Genesis Agent Skills' file format.** The DOE page does not say.

---

## 12. Design lessons

These are my synthesis. Each is tied to the evidence that supports it.

1. **Design the harness, rent the model.** The model plus harness definition ([Anthropic](https://www.anthropic.com/engineering/swe-bench-sonnet)) and the eleven-harness audit ([arXiv 2609.00006](https://arxiv.org/abs/2609.00006)) both put the leverage in the harness. If you are building an agent, you are building a harness.

2. **Start with the smallest loop that works.** mini-swe-agent's ~100-line loop with bash only claims over 74% on SWE-bench Verified ([README](https://github.com/SWE-agent/mini-swe-agent)). Write that first. Add tools only when transcripts show the model struggling.

3. **Spend your effort on tools, and make mistakes impossible rather than discouraged.** Absolute paths ([Anthropic](https://www.anthropic.com/engineering/building-effective-agents)), exact-unique `str_replace` ([Anthropic](https://www.anthropic.com/engineering/swe-bench-sonnet)), a linter that reverts broken edits, and capped search results ([SWE-agent](https://arxiv.org/html/2405.15793)) each prevent a whole class of failure. SWE-agent's ablations show 2 to 8 point swings from single interface choices.

4. **Less context often beats more.** Collapsing old observations beat full history in SWE-agent ([arXiv 2405.15793](https://arxiv.org/html/2405.15793)), and context rot affects every model ([Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)). Load just in time, collapse old outputs, and compact before you have to.

5. **Never let a summary be the only copy.** OpenHands keeps an immutable log and applies condensation as a view on top of it ([arXiv 2511.03690v2](https://arxiv.org/html/2511.03690v2)). Cognition found model-written notes dropped task details ([Cognition](https://cognition.com/blog/devin-sonnet-4-5-lessons-and-challenges)). Log everything, summarize for the model, and keep the log for replay and evals.

6. **Rules in prompts are suggestions. Rules in code are rules.** Claude Code says CLAUDE.md is "context, not enforced configuration" and points to hooks for hard blocks ([memory docs](https://code.claude.com/docs/en/memory)), and its deny-first rule order means no allow rule can undo a deny ([permissions docs](https://code.claude.com/docs/en/permissions)). Put anything that must never happen in a hook, a permission rule or the sandbox.

7. **Isolate in layers, and keep secrets outside the box.** Claude Code's own docs say its Bash sandbox is not a security boundary ([sandboxing docs](https://code.claude.com/docs/en/sandboxing)). The designs that hold up use a throwaway VM or container per session ([Devin](https://docs.devin.ai/onboard-devin/environment/blueprints), [OpenHands](https://arxiv.org/html/2407.16741v3)) and keep credentials outside it behind a checking proxy ([Anthropic](https://www.anthropic.com/engineering/claude-code-sandboxing)).

8. **Parallelize reads, serialize writes.** Multi-agent research beat a single agent by 90.2% at about 15x the tokens ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)), while parallel code writers produce conflicting implicit decisions ([Cognition, 2025](https://cognition.com/blog/dont-build-multi-agents), [Cognition, 2026](https://cognition.com/blog/multi-agents-working)). Use extra agents for search, review and escalation. Keep one agent holding the pen.

9. **A fresh-context reviewer is the cheapest multi-agent win.** Cognition's clean-context review agent finds about 2 bugs per PR ([Cognition, 2026](https://cognition.com/blog/multi-agents-working)). The reviewer works precisely because it has not read the coder's reasoning.

10. **Make the environment reproducible and disposable.** Devin boots a fresh copy of a snapshot every session ([Devin docs](https://docs.devin.ai/onboard-devin/environment/blueprints)), and the SWE-bench Verified harness moved to Docker for reliability ([OpenAI](https://openai.com/index/introducing-swe-bench-verified/)). If you cannot recreate the agent's world from a file, you cannot debug it or evaluate it.

11. **Own your evals, and expect public benchmarks to rot.** SWE-bench went from 1.96% at launch in October 2023 ([arXiv 2310.06770](https://arxiv.org/abs/2310.06770)) to Verified scores Anthropic described as "nearing saturation at >80%" ([Anthropic, Jan 2026](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)) and a Verified set OpenAI calls "increasingly contaminated" ([OpenAI, 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)), all in under two and a half years. Build 20 to 50 tasks from your own real failures, measure pass^k if users need consistency, and read transcripts ([Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)).

12. **For science agents, design around slow, physical, cross-domain actions.** Mailboxes that survive offline agents and pass-by-reference for big data ([Academy](https://arxiv.org/html/2505.05428v3)), split agents across security domains with provenance on every message ([ORNL](https://arxiv.org/abs/2606.31831)), and a standard tool protocol in front of the workflow engine ([Argonne](https://arxiv.org/abs/2604.07681)). The coding-agent patterns transfer. The timescales and trust boundaries do not.

13. **Skills are becoming the portable unit of know-how.** SKILL.md is ahead of MCP in the eleven-harness audit, 9 of 11 against 8 of 11 ([arXiv 2609.00006](https://arxiv.org/abs/2609.00006)), Devin is migrating Knowledge to Skills ([Devin docs](https://docs.devin.ai/product-guides/knowledge)), and DOE calls its agent skills package the first building block of Genesis shared infrastructure ([DOE](https://www.energy.gov/node/4860723)). **My read:** if you want lab knowledge to reach agents, writing good skills is a higher-leverage contribution than writing a new agent.
