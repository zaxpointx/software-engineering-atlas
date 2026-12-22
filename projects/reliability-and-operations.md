# Reliability and operations

Running systems in production and learning from outages.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [How Complex Systems Fail](#how-complex-systems-fail) | beginner | free | An 18-point classic on why complex systems fail, the foundation of blameless post-mortem culture. |
| [Amazon Builders' Library](#amazon-builders-library) | intermediate | free | Free articles from Amazon engineers on retries, overload, shuffle-sharding and safe deployment at scale. |
| [Cloudflare public post-mortems](#cloudflare-public-post-mortems) | intermediate | free | Cloudflare's own detailed outage write-ups, a free library of real large-scale failures and fixes. |
| [Google SRE books (three free online)](#google-sre-books-three-free-online) | intermediate | freemium | Three free Google books on running reliable, secure systems: SLOs, error budgets and postmortems. |

### How Complex Systems Fail

`se-how-complex-systems-fail` | **Who:** University of Chicago Cognitive Technologies Laboratory | **Level:** beginner | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** safety, post-mortems, systems-thinking | **Most students don't know this one**

- **What it is:** A short 18-point treatise by a physician-researcher on why complex systems (healthcare, transport, power) fail [KNOWN]. It was written about patient safety, but software reliability engineers read it widely too [INFERRED].
- **What makes it hard:** It argues that catastrophe needs multiple failures, that complex systems always run in degraded mode, and that 'root cause' is a misleading idea driven by the need to blame [KNOWN]. Hindsight bias makes warning signs look obvious after the fact [KNOWN].
- **What you learn:** You learn the mindset behind blameless post-mortems and why safety is something people continuously create [INFERRED]. It takes about ten minutes to read [INFERRED].
- **Start here:** Read all 18 points, then reread one Cloudflare post-mortem and mark which points it illustrates.
- **Sources (opened 2026-12-19):** <https://how.complexsystems.fail/>

### Amazon Builders' Library

`se-aws-builders-library` | **Who:** Amazon Web Services | **Level:** intermediate | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** resilience, retries, deployment, overload | **Most students don't know this one**

- **What it is:** A collection of articles by senior Amazon engineers on how they design, release and run large systems [KNOWN]. The article list opened without a login or payment on 2026-12-22 [KNOWN]. Titles include 'Timeouts, retries, and backoff with jitter', 'Workload isolation using shuffle-sharding', 'Using load shedding to avoid overload' and 'Avoiding fallback in distributed systems' [KNOWN].
- **What makes it hard:** Each article is a hard-won production lesson about failure modes that only show up at huge scale, such as retry storms and correlated failures [INFERRED]. The writing is short and specific rather than marketing [INFERRED].
- **What you learn:** You get the vocabulary and patterns of real operations engineering (idempotency, jitter, load shedding, safe rollback) that most courses skip [INFERRED].
- **Start here:** Read 'Timeouts, retries, and backoff with jitter', then add exponential backoff with jitter to one script of yours that calls a web API.
- **Sources (opened 2026-12-19):** <https://builder.aws.com/learn/topics/builders-library>, <https://aws.amazon.com/builders-library/>

### Cloudflare public post-mortems

`se-cloudflare-postmortems` | **Who:** Cloudflare | **Level:** intermediate | **Cost:** free | **License:** n/a | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** post-mortems, incidents, resilience

- **What it is:** Cloudflare publishes detailed write-ups of its own outages on its blog, including the November 18, 2025 and December 5, 2025 outages, a January 2026 route leak and a February 2026 outage [KNOWN].
- **What makes it hard:** In both the November and December 2025 outages, a configuration change reached the whole network within seconds, which led to a public resilience plan called ['Code Orange: Fail Small'](https://blog.cloudflare.com/fail-small-resilience-plan/) [KNOWN]. Cloudflare said that work was complete on May 1, 2026 [KNOWN]. The lesson is how one small change can break a large share of the internet [INFERRED]. Few companies publish root-cause detail this quickly and openly [INFERRED].
- **What you learn:** You learn incident timelines, blast radius, configuration-as-code risk and why staged rollouts matter, using real events you may remember [INFERRED].
- **Start here:** Read the 'Cloudflare outage on November 18, 2025' post and write a five-line timeline: trigger, detection, mitigation, root cause, prevention.
- **Sources (opened 2026-12-19):** <https://blog.cloudflare.com/tag/post-mortem/>

### Google SRE books (three free online)

`se-google-sre-books` | **Who:** Google | **Level:** intermediate | **Cost:** freemium | **License:** CC BY-NC-ND 4.0 (original SRE book and Workbook online); CC BY 4.0 (Building Secure and Reliable Systems online) | **Runs on your Mac or Linux laptop:** web or reading

**Topics:** sre, slo, operations

- **What it is:** Google's Site Reliability Engineering books: the original SRE book, The Site Reliability Workbook and Building Secure and Reliable Systems are free to read online; a 2nd edition of the SRE book is sold [KNOWN].
- **What makes it hard:** They define ideas like error budgets, service level objectives and blameless post-mortems that much of the industry now uses [INFERRED]. Building Secure and Reliable Systems joins security and reliability, which are usually taught separately [INFERRED].
- **What you learn:** You learn how to run software, not just write it, which fits an IT background well [INFERRED].
- **Start here:** Read the chapters on service level objectives and on postmortem culture in the free original book, then define one SLO for a site you run.
- **Sources (opened 2026-12-19):** <https://sre.google/books/>
