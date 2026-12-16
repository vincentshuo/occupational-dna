# Reshaping Occupational DNA

**English** · [简体中文](README.zh-CN.md)

**When generative AI changes the tasks inside a job, what should students learn?**

[Read the paper (PDF)](paper/occupational-dna.pdf) · [Methods](docs/methodology.md) · [Data](data/README.md) · [Reproduce the study](docs/reproduction.md)

A court reporter takes down testimony and checks the transcript against the original record. In our 2035 baseline scenario, shorthand loses **2.17 percentage points** of the task mix while verification gains **2.22**. A single automation score for the occupation would hide that distinction.

![Largest modeled task-share changes: debugging to supervision in robotics, scheduling to inspection in repair, and shorthand to verification in court reporting.](docs/assets/task-shifts.svg)

Each row shows the largest decrease and increase relative to the original O\*NET task weights. The two tasks need not balance: the model redistributes shares across the entire occupation. [Inspect the underlying data](data/README.md).

## What changes in the classroom?

We evaluated **32 course records** across three programs. The model flagged **six for redesign** and none for removal. At Generations College, for example, it flagged *Machine Shorthand Theory*. One way to redesign an exercise would be to have students check a machine transcript against testimony and justify each correction.

| Occupation | Tasks | Program and results | Redesign | Rank stability (τ) |
|---|---:|---|---:|---:|
| Robotics engineers | 20 | [Carnegie Mellon · MRSD](data/processed/robustness_summary_mrsd_cmu_O_variants_final.json) | 3 of 17 | 0.83 |
| Supervisors of mechanics, installers and repairers | 20 | [Universal Technical Institute · Diesel Technology](data/processed/robustness_summary_uti_diesel_O_variants_final.json) | 2 of 8 | 0.29 |
| Court reporters and simultaneous captioners | 14 | [Generations College · Court Reporting](data/processed/robustness_summary_generations_court_reporting_O_variants_final.json) | 1 of 7 | 0.14 |

**The shortlist stayed the same, but the rankings moved.** We varied the jobs each program prepares students for, from one occupation to seven. The same courses were flagged at all three settings (Jaccard similarity 1.00). The rankings by contribution to employability were less stable, especially in court reporting. The final column compares the narrowest and widest settings using Kendall’s τ.

These are scenario results, not forecasts of job losses. The recommendations are prompts for curriculum review, not decisions made by the institutions.

## How it works

1. **Choose contrasting occupations.** Six O\*NET descriptors define a three-dimensional space. The same three occupations form the largest triangle at all [three candidate limits](data/processed/max_area_triangle_strict_sensitivity.json).
2. **Build the Task DNA.** Represent each occupation by up to 20 tasks weighted by importance and frequency. Score where AI can substitute for or complement human work across nine capability dimensions.
3. **Model adoption.** Recalculate task shares from 2024 to 2035 under slow, baseline and fast adoption, each at five response strengths.
4. **Review courses.** Compare course descriptions with the changing task mix. Combine employability, humanistic value and AI overlap to recommend `KEEP`, `TRANSFORM` or `PRUNE`.

[Explore the occupational space](docs/assets/occupational-heterogeneity.webp) · [Follow one task through the model](docs/methodology.md) · [See the paper figures](paper/figures)

## Quick start

From the repository root with [uv](https://docs.astral.sh/uv/) and Python 3.14:

```bash
uv sync --locked
uv run pytest -q
uv run occupational-dna reproduce
```

The default run checks the extracted tasks against the saved semantic labels, then writes new results to `build/run-*/`. It needs no model download. See the [reproduction guide](docs/reproduction.md) for fresh MiniLM labels, individual stages and the LaTeX build.

## Repository guide

| Path | Contents |
|---|---|
| [paper/](paper) | Original PDF, LaTeX source, bibliography, figures and tables |
| [occupational_dna/](occupational_dna) · [tests/](tests) | Analysis, command-line entry point and regression tests |
| [data/](data/README.md) | Source records, scenario assumptions and results |
| [docs/](docs) | Methods, reproduction instructions and README visuals |
| [research/](research/README.md) | Literature review and historical materials |

## Citation and license

Team 2621043 (2026). [*Reshaping Occupational DNA: Evolution Strategies in the Generative AI Era*](paper/occupational-dna.pdf). Interdisciplinary Contest in Modeling, Problem F.

The code is available under the [MIT License](LICENSE). Third-party datasets and publications retain their original terms. See [data provenance](data/README.md).
