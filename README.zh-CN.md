# Reshaping Occupational DNA · 重塑职业 DNA

[English](README.md) · **简体中文**

**2026 年美国大学生数学建模竞赛（ICM）** · F 题 · 队号 2621043

[阅读论文（中文版 PDF）](paper/occupational-dna.zh-CN.pdf) · [英文原版](paper/occupational-dna.pdf) · [研究方法](docs/methodology.md) · [数据来源](data/README.md) · [复现指南](docs/reproduction.md)

[![论文选页：摘要、职业分布、任务映射与模拟结果。点击阅读完整论文（PDF）。](docs/assets/paper-preview.webp)](paper/occupational-dna.pdf)

## 生成式 AI 如何改变一份工作的任务构成？

法庭速记员既要当场记录证词，也要对照原始记录核验文本。在模型的 2035 年基准情景中，速记在工作中的占比下降了 **2.17 个百分点**，核验的占比却上升了 **2.22 个百分点**。给整个职业打一个「自动化风险分」，很容易忽略这两项任务的变化方向恰好相反。[查看三个职业的任务份额对比图](docs/assets/task-shifts.zh-CN.svg)。

## 这些变化对课程意味着什么？

我们分析了三个培养项目的 **32 条课程记录**。模型建议改造其中 **6 门**，没有建议删除任何一门。以 Generations College 的《机器速记理论》为例，一种可能的改法是让学生对照庭审证词核查机器生成的记录，并逐条说明修改依据。

| 职业 | 任务数 | 培养项目与分析结果 | 建议改造 | 排名稳定性（τ） |
|---|---:|---|---:|---:|
| 机器人工程师 | 20 | [卡内基梅隆大学 · 机器人系统开发硕士](data/processed/robustness_summary_mrsd_cmu_O_variants_final.json) | 3 / 17 | 0.83 |
| 机械、安装与维修人员的一线主管 | 20 | [Universal Technical Institute · 柴油技术](data/processed/robustness_summary_uti_diesel_O_variants_final.json) | 2 / 8 | 0.29 |
| 法庭速记员与实时字幕员 | 14 | [Generations College · 法庭速记](data/processed/robustness_summary_generations_court_reporting_O_variants_final.json) | 1 / 7 | 0.14 |

**改造名单没变，课程排名却变了。** 我们把每个培养项目面向的就业范围从 1 个职业逐步扩大到 7 个。三种范围下，建议改造的课程完全一致（Jaccard 相似度均为 1.00）。但按课程对就业能力的贡献排序，结果对就业范围的定义很敏感，尤其是法庭速记专业。表中最后一列用 Kendall τ 衡量最窄和最宽两种范围下的排名一致性。

这些结果来自情景模拟，不能用来预测岗位流失。课程建议供教学团队讨论，不代表相关院校已采纳或实施。

## 研究方法

1. **选择差异明显的职业。** 把 O\*NET 的六项指标归纳为三个维度，在空间中寻找面积最大的职业三角形。[三种候选规模](data/processed/max_area_triangle_strict_sensitivity.json)下，选出的职业相同。
2. **构建任务 DNA。** 每个职业最多提取 20 项任务，按重要性和频率赋权，再从九个能力维度评估 AI 对人类工作的替代与互补作用。
3. **模拟任务份额变化。** 在慢速、基准和快速三种 AI 采纳情景下，分别设置五档响应强度，模拟 2024 至 2035 年的任务构成。
4. **评估课程。** 将课程描述与变化后的任务构成进行匹配，结合就业贡献、人文价值和 AI 重叠度，提出保留（`KEEP`）、改造（`TRANSFORM`）或删减（`PRUNE`）建议。

[查看职业分布图](docs/assets/occupational-heterogeneity.webp) · [跟踪一项任务的计算过程](docs/methodology.md) · [浏览论文图表](paper/figures)

## 快速开始

使用 [uv](https://docs.astral.sh/uv/) 和 Python 3.14，在仓库根目录执行：

```bash
uv sync --locked
uv run pytest -q
uv run occupational-dna reproduce
```

默认流程先核对重新提取的任务与已有语义标注，再将结果写入独立的 `build/run-*/` 目录，无需下载模型。重新运行 MiniLM 标注、单独执行各阶段或编译论文，请参阅[复现指南](docs/reproduction.md)。

## 仓库导航

| 目录 | 内容 |
|---|---|
| [paper/](paper) | 英文原版与中文版论文 PDF、LaTeX 源码、参考文献、图表 |
| [occupational_dna/](occupational_dna) · [tests/](tests) | 分析代码、命令行入口与回归测试 |
| [data/](data/README.md) | 原始记录、情景假设与计算结果 |
| [docs/](docs) | 研究方法、复现指南与首页图表 |
| [research/](research/README.md) | 文献调研与历史材料 |

## 引用与许可

Team 2621043（2026）。[*Reshaping Occupational DNA: Evolution Strategies in the Generative AI Era*](paper/occupational-dna.pdf)（[中文版](paper/occupational-dna.zh-CN.pdf)）。美国大学生数学建模竞赛 ICM，F 题。

代码采用 [MIT 许可证](LICENSE)。第三方数据与文献沿用各自的许可条款，详见[数据来源说明](data/README.md)。
