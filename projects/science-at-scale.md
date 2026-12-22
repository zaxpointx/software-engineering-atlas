# Science at scale

Software behind climate models, the LHC and gravitational waves.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [CERN ROOT: the LHC's data analysis framework](#cern-root-the-lhcs-data-analysis-framework) | intermediate | free | CERN's 30-year-old C++ analysis framework for LHC data, now migrating to a new columnar format for the High-Luminosity LHC. |
| [PyCBC: gravitational-wave search software](#pycbc-gravitational-wave-search-software) | intermediate | free | The open-source Python code that helped find the first gravitational waves, with browser tutorials on real LIGO data. |

### CERN ROOT: the LHC's data analysis framework

`se-cern-root` | **Who:** CERN | **Level:** intermediate | **Cost:** free | **License:** LGPL-2.1+ | **Runs on your Mac or Linux laptop:** yes

**Topics:** data-analysis, columnar-storage, schema-evolution, physics

- **What it is:** ROOT is a C++ framework for petabyte data storage, statistics and visualization started in 1995, which grew into the officially supported LHC analysis toolkit [KNOWN]. It stores class descriptions with the data so in many cases newer code can read old files automatically (schema evolution) [KNOWN].
- **What makes it hard:** Its TTree data format is more than 25 years old, and RNTuple is being built as the successor for the High-Luminosity LHC, which is expected to produce 90% of all LHC data [KNOWN]. RNTuple is a new format that is not compatible with TTree, and its [first official on-disk version](https://root.cern/blog/rntuple-binary-format/) came with ROOT 6.34 in November 2024; TTree stays available in ROOT [KNOWN]. Moving a whole field to a new format is a hard migration [INFERRED].
- **What you learn:** You learn columnar storage, schema evolution and how a field plans a format migration years ahead [INFERRED]. ROOT also includes an interactive C++ interpreter: CINT in the paper, [Cling today](https://root.cern/about/) [KNOWN]. That is unusual for a compiled language [INFERRED].
- **Start here:** Install ROOT (conda or the root.cern install page), open the interactive prompt and follow the first 'Getting started' guide on root.cern/learn to fill and draw a histogram.
- **Activity:** 3.4k stars; last push 2026-12-19 (GitHub API for root-project/root, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://ar5iv.labs.arxiv.org/html/1508.07749>, <https://root.cern.ch/blog/rntuple-update/>, <https://github.com/root-project/root>

### PyCBC: gravitational-wave search software

`se-pycbc` | **Who:** PyCBC community (LIGO/Virgo researchers) | **Level:** intermediate | **Cost:** free | **License:** GPL-3.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** signal-processing, python, reproducibility, astronomy | **Most students don't know this one**

- **What it is:** PyCBC is a Python toolkit for finding merging black holes and neutron stars in gravitational-wave data and estimating their parameters; it was used in the first direct detection, GW150914 [KNOWN].
- **What makes it hard:** Signals are far weaker than detector noise, so the search must compare data against huge banks of template waveforms and tell real events from glitches with known false-alarm rates [INFERRED]. Because claims of discovery rest on it, the software must be reproducible and statistically rigorous [INFERRED].
- **What you learn:** You learn signal processing, matched filtering and how scientific Python codes stay reproducible for major results [INFERRED]. The tutorials use real public LIGO data [INFERRED].
- **Start here:** Open the PyCBC-Tutorials repository linked from the PyCBC home page and run the first notebook in your browser to load real detector data.
- **Activity:** 396 stars; last push 2026-12-18 (GitHub API for gwastro/pycbc, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://pycbc.org/pycbc/latest/html/index.html>, <https://github.com/gwastro/pycbc>
