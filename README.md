![Rafael Barragán · Systems Engineering in Colombia. An animated signal traces a route across a contour map.](assets/atlas.svg)

# Rafael Andrés Barragán Barragán

**Systems Engineering Student · Universidad de la Costa (CUC), Colombia**<br>
Software development · Cybersecurity · Networking

I like building interfaces that help people answer a question. In BAQ Fusion, that question was *“Which areas need attention, and why?”* I worked on the map that lets someone move from a regional view to an individual property's risk factors.

My early web projects taught me layout and navigation. Working on a shared codebase taught me to read a contract, account for missing data and explain a change in a pull request. My next goal is to connect that frontend work with a better understanding of APIs, Linux systems and the networks they run on.

## Selected work

### [BAQ Fusion 3.0 ↗](https://github.com/gortizldev/BaqFusion)

[![BAQ Fusion · From zones to properties. Conceptual map showing aggregated zones, property clusters and a selected property.](assets/baq-fieldwork.svg)](https://github.com/gortizldev/BaqFusion/pull/13)

**Collaborative prototype** · `React` `TypeScript` `MapLibre GL JS` `GeoJSON`

BAQ Fusion explores prevention planning for floods, landslides and vegetation fires using **synthetic data**. Its [proposed architecture](https://github.com/gortizldev/BaqFusion/blob/develop/docs/ARCHITECTURE.md) connects a React client to a FastAPI layer and a Python risk engine. The public view aggregates results by zone; the operational interface can inspect individual properties.

| My contribution | Design decision | Merged work |
| :--- | :--- | :--- |
| Responsive interface | Give the dashboard and its modules a shared navigation shell. | [UI foundation #4](https://github.com/gortizldev/BaqFusion/pull/4) |
| Interactive map | Cluster properties in 2D, show risk as columns in 3D, and keep a vector fallback for devices without WebGL. | [Map explorer #13](https://github.com/gortizldev/BaqFusion/pull/13) |
| Territorial dashboard & property detail | Connect the zone overview to inspection priorities and an explanation of each property's assessment. | [Dashboard #14](https://github.com/gortizldev/BaqFusion/pull/14) · [Property view #16](https://github.com/gortizldev/BaqFusion/pull/16) |
| Prevention planner | Connect planning decisions to budget optimization and simulation in the frontend. | [Planner #19](https://github.com/gortizldev/BaqFusion/pull/19) |

### Earlier work · web fundamentals

- **[Rafa-sport](https://github.com/makalisterRb/Rubrica--1)** — a six-product sports catalog. I used Flexbox to keep the cards aligned and anchor links to move between sections.
- **[Game library](https://github.com/makalisterRb/paguina-3)** — a five-title gallery. CSS Grid lets the covers reflow as the screen narrows.

## Toolkit

![Code](assets/code.svg) **Languages & web**  Python · JavaScript · HTML · CSS

![Branches](assets/branch.svg) **Version control**  Git · GitHub

![Terminal](assets/terminal.svg) **Systems & security practice**  Linux · Kali Linux · computer networking · information security · ethical hacking in authorized environments

**Currently exploring:** full-stack architecture, MapLibre, interactive 2D/3D maps and geospatial data visualization. One question I keep coming back to: when does a third dimension clarify a pattern, and when is a flat map easier to read?

**Career direction:** I want to contribute to software teams building accessible, data-informed tools and deepen my understanding of how those tools are secured and operated.

## Public GitHub activity

<!-- activity:start -->
GitHub contribution window: **2025-12-07 → 2026-12-10**. Refreshed weekly.

| Profile contributions | Commit contributions | Pull requests opened |
| ---: | ---: | ---: |
| 183 | 168 | 5 |

![Weekly contribution totals over the last twelve weeks, including the current week.](assets/activity.svg)

**Repository languages:** HTML 100.0%. Measured by GitHub Linguist in bytes across my public, non-fork repositories, excluding this profile. Collaborative work appears separately above.

**Recently updated, merged PRs:** [gortizldev/BaqFusion#19](https://github.com/gortizldev/BaqFusion/pull/19) · [gortizldev/BaqFusion#16](https://github.com/gortizldev/BaqFusion/pull/16) · [gortizldev/BaqFusion#14](https://github.com/gortizldev/BaqFusion/pull/14)
<!-- activity:end -->

[Browse my repositories](https://github.com/makalisterRb?tab=repositories) · [Public pull requests](https://github.com/pulls?q=is%3Apr+author%3AmakalisterRb+is%3Apublic) · [BAQ Fusion development branch](https://github.com/gortizldev/BaqFusion/tree/develop)
