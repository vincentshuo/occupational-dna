# Data guide

The [analysis](../docs/reproduction.md) runs from the checked-in snapshot. You do not need to download the historical collection again.

## Inputs

| Source | Role |
|---|---|
| [O\*NET 30.1](raw/onet/db_30_1_text) · [original database](https://www.onetcenter.org/database.html) | Occupational descriptors, task statements, ratings and related occupations. Derived profiles select, weight and annotate the source tasks. |
| [Program catalog](raw/curricula/programs.json) | Program durations, target occupations and links to institutional catalogs. Individual [curriculum files](raw/curricula) include collection dates and course descriptions. |
| [Adoption anchors](processed/adoption_anchors.json) · [scenario parameters](processed/adoption_scenarios.json) · [source notes](processed/adoption_sources.md) | Assumptions for the quarterly 2024–2035 simulation. |
| [Target occupation sets](processed/o_variants_related_occupations.json) | Narrow, medium and wide employment definitions used in sensitivity tests. |
| [Capability references](processed/authoritative_sc_sources_domainpack.md) | Context for the nine dimensions. The semantic labels are model inputs, not measurements of actual automation. |

## Trace the results

| Occupation | Labeled tasks | Baseline, η = 1 | Reallocation metrics |
|---|---|---|---|
| Robotics engineers | [20 tasks](processed/task_dna_17-2199.08_authoritative_sc.csv) | [Shares](processed/p_share_17-2199.08_Baseline_eta1.0.csv) | [All scenarios](processed/reallocation_metrics_17-2199.08.csv) |
| Repair supervisors | [20 tasks](processed/task_dna_49-1011.00_authoritative_sc.csv) | [Shares](processed/p_share_49-1011.00_Baseline_eta1.0.csv) | [All scenarios](processed/reallocation_metrics_49-1011.00.csv) |
| Court reporters and captioners | [14 tasks](processed/task_dna_27-3092.00_authoritative_sc.csv) | [Shares](processed/p_share_27-3092.00_Baseline_eta1.0.csv) | [All scenarios](processed/reallocation_metrics_27-3092.00.csv) |

Join on `task_id` within each occupation. `w` is the original task weight; `p_ij` is the modeled share at time `t`. The chart uses `100 × (p_ij − w)` at 2035. The initial extraction CSVs contain placeholder scores; use the `_authoritative_sc.csv` files for `s`, `c` and `mu_task`. See the [schema migration](../docs/MIGRATION_mu_semantics.md) for `mu_occ`.

The [data dictionary](data_dictionary.md) is a historical inventory in Chinese, not a list of prerequisites. The wider collection includes exploratory datasets not used by this pipeline. The [original download notes](../research/archive/download-notes.zh-CN.md) document missing auxiliary files and the broad retrieval script. Running that script may modify the snapshot; it is not a reproduction step.

O\*NET data come from the U.S. Department of Labor, Employment and Training Administration. See [O\*NET licensing and attribution](https://www.onetcenter.org/license_db.html). The MIT license for the code does not supersede terms for external data, catalog descriptions or publications.
