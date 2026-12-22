# Data and I/O at scale

Moving and storing petabytes to exabytes of science data.

Part of the [software engineering atlas](../README.md). Easiest first. Tags: **[KNOWN]** stated in the linked source, **[INFERRED]** our reasoning, **[UNKNOWN]** looked for and not found.

| Entry | Level | Cost | In one line |
|---|---|---|---|
| [HDF5: a data format built to last decades](#hdf5-a-data-format-built-to-last-decades) | intermediate | free | The 1998 scientific data format built so newer versions can read older files, a lesson in long-term compatibility. |
| [Rucio and the Worldwide LHC Computing Grid](#rucio-and-the-worldwide-lhc-computing-grid) | advanced | free | The system that keeps exabytes of LHC data copied across 120+ sites worldwide using declarative replication rules. |

### HDF5: a data format built to last decades

`se-hdf5` | **Who:** The HDF Group (spun out of NCSA) | **Level:** intermediate | **Cost:** free | **License:** BSD-3-Clause | **Runs on your Mac or Linux laptop:** yes

**Topics:** file-formats, compatibility, scientific-data, long-term-maintenance

- **What it is:** HDF5 is a self-describing file format and library for large scientific data [INFERRED]. The HDF project began at NCSA (University of Illinois) in 1987, and its newsletter of November 6, 1998 announced HDF5 1.0.0, the first official release [KNOWN].
- **What makes it hard:** Science data has to stay readable for decades, so newer HDF5 libraries are built to read files written by older ones [INFERRED]. That means code changed today must still open data from the 1990s, while choosing file-format defaults that older readers can still handle [INFERRED].
- **What you learn:** You learn what long-term compatibility costs in a file format, a lesson that applies to any API or database schema [INFERRED]. The HDF5 team also used PSIP, a method from the exascale program, to improve its documentation, move to GitHub and set coding standards [KNOWN, see the IDEAS-ECP entry].
- **Start here:** Read the HDF5 backward/forward compatibility FAQ, then use h5py in Python to write a dataset with attributes and inspect it with h5dump.
- **Activity:** 1.0k stars; last push 2026-12-19 (GitHub API for HDFGroup/hdf5, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://www.hdfgroup.org/about-us/>, <https://github.com/HDFGroup/hdf5>, <https://www.hdfgroup.org/wp-content/uploads/2023/03/Newsletter38.txt> (opened 2026-12-22), <https://bssw.io/blog_posts/recent-successes-with-psip-on-hdf5> (opened 2026-12-22)

### Rucio and the Worldwide LHC Computing Grid

`se-rucio-wlcg` | **Who:** CERN, ATLAS collaboration and partners | **Level:** advanced | **Cost:** free | **License:** Apache-2.0 | **Runs on your Mac or Linux laptop:** partly

**Topics:** distributed-data, declarative-systems, grid-computing, physics | **Most students don't know this one**

- **What it is:** Rucio is the distributed data management system built for ATLAS; ATLAS and CMS now each manage more than an exabyte with it, across over 120 sites for ATLAS, with tens of petabytes moved daily [KNOWN]. It runs on the WLCG, which links more than 170 computing sites in over 40 countries [KNOWN].
- **What makes it hard:** Users write declarative 'replication rules' (how many copies, where, for how long) and daemons make reality match, retrying through constant failures of disks and networks worldwide [KNOWN for rules and daemons, INFERRED for failure handling]. At the end of 2018 the ATLAS catalog already held about 960 million files [KNOWN].
- **What you learn:** You learn declarative, self-healing system design (like Kubernetes, but for data) and how a catalog stays consistent at billion-file scale [INFERRED]. DUNE, Belle II, LIGO/Virgo, SKA and others also use it [KNOWN].
- **Start here:** Read sections 2 and 3 of the Rucio paper (concepts and architecture), then draw the client, server, daemon and database layers and label where a replication rule is enforced.
- **Activity:** 328 stars; last push 2026-12-14 (GitHub API for rucio/rucio, checked 2026-12-19).
- **Sources (opened 2026-12-19):** <https://ar5iv.labs.arxiv.org/html/1902.09857>, <https://ep-news-wp.web.cern.ch/?p=6782>, <https://wlcg-public.web.cern.ch/>, <https://github.com/rucio/rucio>
