"""Render the bilingual README chart from the study snapshot."""

import csv
from pathlib import Path
from xml.sax.saxutils import escape

CASES = [
    ("17-2199.08", ("Robotics engineering", "机器人工程"),
     "16521", ("Debug programs", "调试程序"), "16509", ("Supervise staff", "指导技术人员")),
    ("49-1011.00", ("Repair supervision", "维修管理"),
     "2912", ("Schedule work", "安排工作进度"), "2929", ("Inspect repairs", "检验维修质量")),
    ("27-3092.00", ("Court reporting", "法庭速记与实时字幕"),
     "8653", ("Take shorthand", "速记记录"), "8662", ("Verify transcripts", "核验庭审记录")),
]


def changes(data: Path, soc: str) -> dict[str, float]:
    with (data / f"task_dna_{soc}_authoritative_sc.csv").open(encoding="utf-8") as f:
        weights = {row["task_id"]: float(row["w"]) for row in csv.DictReader(f)}
    with (data / f"p_share_{soc}_Baseline_eta1.0.csv").open(encoding="utf-8") as f:
        return {row["task_id"]: 100 * (float(row["p_ij"]) - weights[row["task_id"]])
                for row in csv.DictReader(f) if float(row["t"]) == 2035}


def render(data: Path, zh: bool) -> str:
    ink, muted, loss, gain = "#152e39", "#465e69", "#b74124", "#007368"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="416" viewBox="0 0 1040 416">',
           '<rect width="1040" height="416" fill="#f5f8f7"/>',
           '<g font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif">']

    def text(x, y, value, size=20, color=ink, weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>')

    text(30, 45, "哪些任务的占比变化最大？" if zh else "Which tasks shift the most?", 30, ink, 700)
    text(1010, 44, "2035 年基准情景   /   η = 1" if zh else "2035 BASELINE   /   η = 1", 18, muted, 500, "end")
    text(30, 83, "职业领域" if zh else "Occupation", 18, muted)
    text(583, 83, "份额下降" if zh else "Lower share", 18, loss, 600, "end")
    text(627, 83, "份额上升" if zh else "Higher share", 18, gain, 600)
    for i, (soc, title, low, left, high, right) in enumerate(CASES):
        delta = changes(data, soc)
        if delta[low] != min(delta.values()) or delta[high] != max(delta.values()):
            raise ValueError(f"Update task captions for {soc}")
        y = 147 + i * 90
        svg.append(f'<path d="M30 {y-48}H1010" stroke="#cddad8"/>')
        text(30, y - 3, title[zh], 21, ink, 700)
        text(30, y + 22, soc, 17, muted)
        for task, label, color, side in [(low, left, loss, -1), (high, right, gain, 1)]:
            dx = delta[task] * 89
            x = 605 + 8 * side
            text(x, y - 9, label[zh], 20, ink, 400, "end" if side < 0 else "start")
            svg.append(f'<path d="M605 {y+13}h{dx:.2f}" stroke="{color}" stroke-width="16"/>')
            text(x + dx, y + 20, f"{delta[task]:+.2f}", 20, color, 700, "end" if side < 0 else "start")
    svg.append('<path d="M605 66V366" stroke="#9cb2b5"/>')
    text(30, 397, "与原始任务权重相比的变化，单位为百分点。" if zh else
         "Change from original task weights, in percentage points.", 18, muted)
    return "\n".join([*svg, "</g></svg>", ""])


if __name__ == "__main__":
    for zh, filename in [(False, "task-shifts.svg"), (True, "task-shifts.zh-CN.svg")]:
        (Path("docs/assets") / filename).write_text(render(Path("data/processed"), zh), encoding="utf-8")
