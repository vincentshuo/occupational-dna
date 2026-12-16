# From a job title to a course recommendation

[Paper](../paper/occupational-dna.pdf) · [Data guide](../data/README.md) · [Run the analysis](reproduction.md)

## Selecting cases

The [selection script](../occupational_dna/onet_triangle_search_all.py) projects six O\*NET descriptors onto three axes: digital work, physical work and an intellectual-property risk proxy. It searches for the largest triangle with one vertex from each [domain](../data/processed/domain_mapping_used.md). The domains are modeling choices: court reporting falls in the third group through SOC prefix 27.

![Selected occupations in three-dimensional feature space](assets/occupational-heterogeneity.webp)

At candidate limits of 200, 400 and 800, the [same triangle](../data/processed/max_area_triangle_strict_sensitivity.json) wins with area 0.262221. The limits are search settings, not counts of eligible occupations. These deliberately contrasting cases are not a representative sample of the labor market.

## Following a task

Consider **task 8653**, taking shorthand. In the [court reporting profile](../data/processed/task_dna_27-3092.00_authoritative_sc.csv), it has initial weight `w = 0.097478`. The profile includes 14 tasks. Robotics and maintenance supervision each reach the cap of 20. The weights use importance and frequency ratings, not observed time sheets.

The [labeling stage](../occupational_dna/relabel_task_dna_authoritative_sc.py) compares task text with nine capability profiles. It assigns substitution `s` and complementarity `c`. For shorthand, `s = 0.90` and `c = 0.50`, so the net task score is `−0.40`. These are model scores, not probabilities of job loss.

For adoption level $A(t)$ and response strength $\eta$, the [forecast](../occupational_dna/adoption_task_share_forecast.py) computes:

$$
q_j(t) = w_j\left[1-A(t)+A(t)\exp\left(\eta(c_j-s_j)\right)\right], \qquad
p_j(t) = \frac{q_j(t)}{\sum_k q_k(t)}.
$$

In the [2035 baseline](../data/processed/p_share_27-3092.00_Baseline_eta1.0.csv) with η = 1, shorthand accounts for 7.58% of the portfolio, down 2.17 percentage points from its initial weight. Verification (task 8662) moves from 5.98% to 8.20%. The comparison uses `w`, **not** the 2024 simulation, which already assumes adoption. Changes in shares do not imply changes in hours or headcount.

## Comparing task shares

![Largest modeled decreases and increases in task shares for robotics engineers, repair supervisors and court reporters.](assets/task-shifts.svg)

Each row shows the largest decrease and increase relative to the original O\*NET task weights. The two changes need not balance because the model redistributes shares across all tasks in the occupation. [中文版图表](assets/task-shifts.zh-CN.svg) · [Underlying data](../data/README.md)

## Reviewing a curriculum

The [course analysis](../occupational_dna/curriculum_pruner.py) compares course descriptions and tasks using text similarity. It uses the program's expected graduation horizon, not the 2035 chart endpoint. The [second pass](../occupational_dna/recompute_ai_overlap_v2.py) recalculates overlap and applies within-program quantiles, weighted by credits where available.

The [sensitivity analysis](../occupational_dna/o_variants_sensitivity.py) varies target occupations while holding humanistic and AI-overlap scores fixed. It reports two distinct questions:

- **Do the same courses qualify for redesign?** Jaccard similarity compares the sets labeled `TRANSFORM`. A value of 1 means they match exactly.
- **Do courses retain their relative order?** Kendall’s τ compares rankings by employability contribution. The README uses the narrow versus wide comparison.

The results depend on the chosen programs, descriptions, scores and adoption paths. A stable shortlist under this particular stress test does not validate the scores against actual teaching or employment outcomes.
