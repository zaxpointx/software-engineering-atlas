# What's this problem called?

You can't look up a fix until you know the name. Find what you're seeing, learn the name, try the first move, then read the source.

Sources checked 2026-12-22.

## Data and money

### The customer got charged twice

**This is called missing idempotency.** With idempotency, a repeated request should have the same effect as one. Give each action a unique key, save the key with the result, and return the saved result if the key shows up again. Disabling the button helps, but retries and lost connections still send doubles.

Read: [Zalando API guidelines](https://github.com/zalando/restful-api-guidelines/blob/53e2970008ca2a59321daa507030774cbcf37662/chapters/http-headers.adoc), [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Webhook_Security_Cheat_Sheet.md) [KNOWN]

### Two people saved, and one person's work vanished

**This is called the lost update problem.** The second save overwrote the first. Send a version number with each edit and refuse the save if the version has moved on. The name for that fix is optimistic concurrency control.

Read: [MDN](https://github.com/mdn/content/blob/c67af599f32b9df8bb049572d2b7e58736e15a5f/files/en-us/web/http/guides/conditional_requests/index.md), [Microsoft API guidelines](https://github.com/microsoft/api-guidelines/blob/1c58ca7f1eb51768cb4e21facd6ce0154ee4db64/azure/ConsiderationsForServiceDesign.md) [KNOWN]

### It works alone but breaks when two things happen at once

**This is called a race condition.** The result depends on who gets there first. Make the check and the change one step, using a row lock, a database constraint, or an update that only goes through if the check still holds. Wrapping both in an ordinary transaction is often not enough, because most databases still let another request slip in between.

Inside one program, like several threads adding 1 to the same number, put a lock (a mutex) around the update or use an atomic counter. Then only one thread changes the number at a time.

Read: [OWASP cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0/cheatsheets/Business_Logic_Security_Cheat_Sheet.md#prevent-race-conditions-on-sensitive-operations), [Learn Go with Tests on locks and atomic counters](https://quii.gitbook.io/learn-go-with-tests/go-fundamentals/sync) [KNOWN]

### One page fires hundreds of tiny database queries

**This is called the N+1 query problem.** You fetch a list, then query once per item. Fetch the related rows in one batch or a join.

Read: [Supabase Postgres guide](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/data-n-plus-one.md) [KNOWN]

### Changing a table froze the whole app

**This is called a blocking migration.** Some schema changes lock the table while they run, so everything else waits. Use the safe version of the change, and set a lock timeout so it gives up instead of queueing everyone.

Read: [Strong Migrations](https://github.com/ankane/strong_migrations/blob/6556c578a895a585af27d0d5ed29acfda201c25f/README.md#migration-timeouts) [KNOWN]

### Going to page 5,000 is very slow

**This is called offset pagination.** The database still walks past every row you skipped. Use a cursor: ask for rows after the last one you saw.

Read: [Supabase Postgres guide](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/references/data-pagination.md), [Zalando API guidelines](https://github.com/zalando/restful-api-guidelines/blob/53e2970008ca2a59321daa507030774cbcf37662/chapters/pagination.adoc) [KNOWN]

### People keep seeing old data after an update

**This is called a stale cache.** A saved copy outlived the truth. Decide how each copy expires or gets cleared, and what happens if that step fails.

Read: [System Design Primer](https://github.com/donnemartin/system-design-primer/blob/ae9bbd7b02d90b9866215de185217d33f39ab733/README.md#when-to-update-the-cache), [MDN](https://github.com/mdn/content/blob/c67af599f32b9df8bb049572d2b7e58736e15a5f/files/en-us/web/http/guides/caching/index.md) [KNOWN]

### Times are off by a few hours

**This is called a time zone bug.** Store and send exact moments in UTC, written with a Z at the end like `2015-05-28T14:07:17Z`, and convert only when you show them.

Read: [Zalando API guidelines](https://github.com/zalando/restful-api-guidelines/blob/53e2970008ca2a59321daa507030774cbcf37662/chapters/data-formats.adoc) [KNOWN]

## Keeping it running

### One slow service takes everything else down

**This is called a cascading failure.** Callers pile up waiting, run out of resources and fail too. Set timeouts, limit how much work can wait, and turn extra work away early. A circuit breaker stops calling a service that keeps failing.

Read: [Google SRE book on deadlines](https://sre.google/sre-book/addressing-cascading-failures/#xref_cascading-failure_latency-and-deadlines), [Google SRE book on queues](https://sre.google/sre-book/addressing-cascading-failures/#xref_cascading-failure_queue-management), [Microsoft on circuit breakers](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) [KNOWN]

### Everyone retries at once and makes the outage worse

**This is called a retry storm.** Wait longer after each failure (exponential backoff), add randomness (jitter), and cap the number of tries. Retry at one layer only.

Read: [Google SRE book](https://sre.google/sre-book/addressing-cascading-failures/#retires) [KNOWN]

### Too many visitors and it falls over

**This is called overload.** Refuse some requests quickly so the rest still work (load shedding), and give a simpler answer when busy (graceful degradation).

Read: [Google SRE book](https://sre.google/sre-book/addressing-cascading-failures/#xref_cascading-failure_load-shed-graceful-degredation) [KNOWN]

### Memory keeps climbing until it crashes

**This is called a memory leak.** Something is kept that should have been let go. Track memory over time, compare two snapshots, and look at what grew. A restart hides it; it does not fix it.

Read: [Node.js best practices](https://github.com/goldbergyoni/nodebestpractices/blob/dc3d60c29d5483d9ea99cf261bbd6203516a2ba7/sections/production/measurememory.md), [The Missing Semester](https://github.com/missing-semester/missing-semester/blob/1d695c94ccafdce3f06d6b9dfe3e6f106097693a/_2026/debugging-profiling.md) [KNOWN]

### If this one machine dies, we are done

**This is called a single point of failure.** Run more than one copy of anything you cannot lose, and test what happens when one stops.

Read: [Architecture of Open Source Applications](https://github.com/aosabook/aosabook/blob/12308deff812eb3a4fa4e210ae5496e154961311/docs/en/v2/distsys.html), [Microsoft engineering playbook](https://github.com/microsoft/code-with-engineering-playbook/blob/0bf3f2ca72e4524238958a0c325bb4170642acad/docs/non-functional-requirements/disaster-recovery.md) [KNOWN]

### We have backups but never tried to use one

**This is called an untested restore.** What matters is getting data back, so practise restoring on a schedule and time it.

Read: [Google SRE book](https://sre.google/sre-book/data-integrity/#knowing-that-data-recovery-will-work-yDs9uoCA), [Microsoft engineering playbook](https://github.com/microsoft/code-with-engineering-playbook/blob/0bf3f2ca72e4524238958a0c325bb4170642acad/docs/non-functional-requirements/disaster-recovery.md) [KNOWN]

### The alarm goes off all night and people ignore it

**This is called alert fatigue.** Page a person only for something users feel and someone can act on now. Everything else can wait or be deleted.

Read: [Google SRE workbook](https://sre.google/workbook/on-call/#alerting), [Microsoft engineering playbook](https://github.com/microsoft/code-with-engineering-playbook/blob/0bf3f2ca72e4524238958a0c325bb4170642acad/docs/observability/alerting.md) [KNOWN]

### Nobody agrees how reliable is reliable enough

**This is called a service level objective (SLO).** Pick a number users would notice, such as 99.9% of requests succeed. The small amount allowed to fail is the error budget, and it decides when to slow down releases.

Read: [Google SRE book](https://sre.google/sre-book/embracing-risk/#forming-your-error-budget-vJs8iDio), [Google SRE workbook](https://sre.google/workbook/implementing-slos/#establishing-an-error-budget-policy) [KNOWN]

### I cannot follow one request across services

**This is called a missing correlation ID.** Give each request an ID at the front door, pass it along, and put it in every log line.

Read: [Microsoft engineering playbook](https://github.com/microsoft/code-with-engineering-playbook/blob/0bf3f2ca72e4524238958a0c325bb4170642acad/docs/observability/correlation-id.md), [Node.js best practices](https://github.com/goldbergyoni/nodebestpractices/blob/dc3d60c29d5483d9ea99cf261bbd6203516a2ba7/sections/production/assigntransactionid.md) [KNOWN]

### After an outage everyone looks for someone to blame

**This is called the need for a blameless postmortem.** Write down what happened, why it made sense at the time, and what will change in the system.

Read: [Google SRE book](https://sre.google/sre-book/postmortem-culture/#googles-postmortem-philosophy), [PagerDuty postmortem guide](https://github.com/PagerDuty/postmortem-docs/blob/88e5e97be2131780cdf54624a35791ca560e03c7/docs/culture/blameless.md) [KNOWN]

## Shipping and working together

### The test passes on my computer and fails on theirs

**This is called a non-hermetic test.** It leans on something outside itself, such as local files or a live service. Make the test bring everything it needs.

Read: [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch23.html#hermetic_testing) [KNOWN]

### The test fails sometimes for no reason

**This is called a flaky test.** There is a reason: timing, order, shared state or the network. Find it, because people soon ignore tests that cry wolf.

Read: [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch11.html#flaky_tests_are_expensive), [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch13.html#determinism) [KNOWN]

### I want only a few users to get the new version first

**This is called a canary or staged rollout.** Send it to a small share, compare it with the old version, then widen. A feature flag lets you switch it off without a new release.

Read: [Google SRE workbook](https://sre.google/workbook/canarying-releases/#release-engineering-and-canarying), [Google SRE book](https://sre.google/sre-book/reliable-product-launches/#gradual-and-staged-rollouts-yDsrIPFV) [KNOWN]

### The new release broke things

**This is called a bad release, and the fix is a rollback.** Go back first, investigate second. That only works if you planned it, so check that old code still works with the new data.

Read: [Google SRE book](https://sre.google/sre-book/service-best-practices/#progressive-rollouts-ZKsBhMp), [Microsoft engineering playbook](https://github.com/microsoft/code-with-engineering-playbook/blob/0bf3f2ca72e4524238958a0c325bb4170642acad/docs/CI-CD/continuous-delivery.md) [KNOWN]

### It used to work and I do not know which change broke it

**This is called a job for git bisect.** Git tries the commit halfway between good and bad, again and again, until one commit is left.

Read: [Pro Git](https://github.com/progit/progit2/blob/a013e3230a1207cfa5ae94d28ba7d2021063c337/book/07-git-tools/sections/debugging.asc) [KNOWN]

### I deleted commits I needed

**This is called a job for git reflog.** Git usually keeps lost commits for a while. The reflog on your computer lists where you have been, so you can find the lost commit and put a new branch on it.

Read: [Pro Git](https://github.com/progit/progit2/blob/a013e3230a1207cfa5ae94d28ba7d2021063c337/book/10-git-internals/sections/maintenance.asc), [Microsoft engineering playbook](https://github.com/microsoft/code-with-engineering-playbook/blob/0bf3f2ca72e4524238958a0c325bb4170642acad/docs/source-control/git-guidance/README.md) [KNOWN]

### Reviews turn into arguments about style

**This is called a missing style guide.** Let a formatter settle style, keep each change small, and mark optional remarks as optional.

Read: [Google code review guide](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/reviewer/looking-for.md), [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch09.html#write_small_changes) [KNOWN]

### Only one person knows how it works, and they might leave

**This is called a low bus factor.** It counts how many people you could lose before the project is stuck. Give each area a main owner and a backup owner, write down how it works, and share work early so a second person has seen it.

Read: [Software Engineering at Google, chapter 2](https://abseil.io/resources/swe-book/html/ch02.html) [KNOWN]

### The code is a mess and I am scared to touch it

**This is called code that needs refactoring.** Get tests around it first. Then change the shape in small steps, separate from any change in behavior.

Read: [Learn Go with Tests](https://github.com/quii/learn-go-with-tests/blob/592e9f747e9e851af40eb0a5cb0ac4fe86ef18a6/refactoring-checklist.md), [Google code review guide](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/review/developer/small-cls.md) [KNOWN]

## AI and screens

### The AI agent gets worse the longer it runs

**This is called context rot.** The more text a model has to look at, the worse it gets at using it, even before it hits the limit (the context window). Keep each agent's job small, and replace long history with a short summary.

Read: [Anthropic engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), [12-Factor Agents](https://github.com/humanlayer/12-factor-agents/blob/d20c728368bf9c189d6d7aab704744decb6ec0cc/content/factor-10-small-focused-agents.md), [The Missing Semester](https://github.com/missing-semester/missing-semester/blob/1d695c94ccafdce3f06d6b9dfe3e6f106097693a/_2026/agentic-coding.md) [KNOWN]

### People cannot read the text on the screen

**This is called low color contrast.** Check the contrast ratio of text against its background. WCAG level AA asks for at least 4.5 to 1 for normal text and 3 to 1 for large text.

Read: [MDN](https://github.com/mdn/content/blob/c67af599f32b9df8bb049572d2b7e58736e15a5f/files/en-us/web/accessibility/guides/understanding_wcag/perceivable/color_contrast/index.md), [WCAG 2.2](https://www.w3.org/TR/WCAG22/#contrast-minimum) [KNOWN]

### The page is useless without a mouse

**This is called missing keyboard access.** Everything clickable needs to work from the keyboard, usually by pressing Tab, and show a visible outline when selected. Use real buttons and links and you get most of this free.

Read: [MDN](https://github.com/mdn/content/blob/c67af599f32b9df8bb049572d2b7e58736e15a5f/files/en-us/web/accessibility/guides/understanding_wcag/operable/index.md), [MDN](https://github.com/mdn/content/blob/c67af599f32b9df8bb049572d2b7e58736e15a5f/files/en-us/web/accessibility/guides/accessible_web_applications_and_widgets/index.md) [KNOWN]

## Where this came from

Opened 2026-12-22. The GitHub links point to the exact version we read, so they do not change. Links to other sites show whatever is live now. The advice is our short summary of the linked page. The match between a symptom and a name is our judgment, and one symptom can have more than one cause. [INFERRED] Security symptoms are in the [Cyber atlas version](https://github.com/zaxpointx/cyber-learning-atlas/blob/main/guides/whats-this-called.md).
