# Flight and safety-critical software

Code that flies spacecraft and cannot be patched by walking over to it.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [F Prime (F'): JPL's flight software framework behind Ingenuity](#f-prime-f-jpls-flight-software-framework-behind-ingenuity) | intermediate | free | JPL's open-source flight software framework that flew the Ingenuity Mars helicopter; you can build a project on your laptop. |
| [NASA core Flight System (cFS)](#nasa-core-flight-system-cfs) | advanced | free | NASA Goddard's reusable spacecraft software framework, used on 40+ missions, that you can run on a Linux laptop. |

### F Prime (F'): JPL's flight software framework behind Ingenuity

`se-fprime` | **Who:** NASA Jet Propulsion Laboratory | **Level:** intermediate | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** yes

**Topics:** flight-software, components, code-generation, embedded

- **What it is:** F Prime is JPL's component-based flight software framework, open-sourced in 2017, that ran the Ingenuity Mars Helicopter, which made the first powered controlled flight on another planet in April 2021 [KNOWN]. It also flew on ISS-RapidScat and the ASTERIA CubeSat [KNOWN].
- **What makes it hard:** Components talk through typed ports and are wired together in a model, then code is auto-generated, so reliability comes from structure rather than discipline alone [KNOWN for ports and code generation, INFERRED for the reliability point]. Ingenuity mixed custom-made parts with off-the-shelf ones, many from cell phone technology, including its two cameras [KNOWN]. That is an unusual risk trade for a Mars mission [INFERRED].
- **What you learn:** You learn component architectures, model-driven code generation and unit testing for embedded systems, with a real Mars pedigree [INFERRED].
- **Start here:** pip install fprime-bootstrap, create a project with fprime-bootstrap project, and complete the official HelloWorld tutorial.
- **Activity:** 11.9k stars; last push 2026-12-19 (GitHub API for nasa/fprime, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://fprime.jpl.nasa.gov/overview/>, <https://www.jpl.nasa.gov/news/meet-the-open-source-software-powering-nasas-ingenuity-mars-helicopter/>, <https://github.com/nasa/fprime>, <https://github.com/nasa/fprime/blob/devel/docs/user-manual/overview/03-port-comp-top.md> (opened 2026-12-22)

### NASA core Flight System (cFS)

`se-nasa-cfs` | **Who:** NASA Goddard Space Flight Center | **Level:** advanced | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** flight-software, real-time, architecture, embedded

- **What it is:** cFS is NASA's reusable flight software framework, made of the core Flight Executive, an OS abstraction layer and a platform support package, running on Linux, RTEMS, VxWorks and, more recently, QNX [KNOWN]. NASA says it has powered 40+ missions, and it was selected for Lunar Gateway [KNOWN].
- **What makes it hard:** Flight software cannot be patched by a technician after launch, and the same apps must move across different processors and real-time operating systems, which is why cFS insists on strict layering and a publish/subscribe software bus [KNOWN for layering and bus, INFERRED for the motive]. The repo itself warns the demo bundle is not a flight distribution [KNOWN].
- **What you learn:** You learn layered architecture, OS abstraction and message-bus design under real-time constraints [INFERRED].
- **Start here:** Follow the cFS README quick start on a Linux machine or VM: make native_std.prep, install and run core-cpu1, then read the startup messages to see each app register on the software bus.
- **Activity:** 1.6k stars; last push 2026-12-19 (GitHub API for nasa/cFS, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://github.com/nasa/cFS>, <https://etd.gsfc.nasa.gov/capabilities/core-flight-system/>, <https://etd.gsfc.nasa.gov/capabilities/core-flight-system/news/> (opened 2026-12-22), <https://github.com/nasa/cFE/blob/main/docs/src/cfe_sb.dox> (opened 2026-12-22)
