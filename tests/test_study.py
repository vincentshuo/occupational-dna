import json
import re
from pathlib import Path
from xml.etree import ElementTree

import pytest

from occupational_dna.aggregate_authoritative_sc import aggregate_task_dna
from occupational_dna.cli import SOCS, prepare, task_signature
from occupational_dna.readme_chart import render

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed"


def test_run_starts_without_stale_results(tmp_path):
    prepare(ROOT, tmp_path)
    assert (tmp_path / "data/raw/curricula/programs.json").is_file()
    assert (tmp_path / "data/raw/onet/db_30_1_text/Task Ratings.txt").is_file()
    assert (tmp_path / "data/data_dictionary.md").is_file()
    assert not list((tmp_path / "data/processed").glob("course_metrics*"))


@pytest.mark.parametrize("soc,count", list(zip(SOCS, (20, 20, 14), strict=True)))
def test_profile_matches_snapshot(soc, count, tmp_path):
    source = DATA / f"task_dna_{soc}_authoritative_sc.csv"
    assert len(task_signature(source)) == count
    assert task_signature(source) == task_signature(DATA / f"task_dna_{soc}.csv")
    result = aggregate_task_dna(source, tmp_path / "aggregate.json")
    expected = json.loads((DATA / f"task_dna_{soc}_authoritative_agg.json").read_text())
    assert result["mu_occ"] == pytest.approx(expected["mu_occ"])
    for name in ("weighted_hist_s", "weighted_hist_c", "weighted_hist_mu_task"):
        assert sum(result[name].values()) == pytest.approx(1, abs=1e-5)
        assert result[name] == expected[name]


@pytest.mark.parametrize("program,total,redesign", [
    ("mrsd_cmu", 17, 3), ("uti_diesel", 8, 2), ("generations_court_reporting", 7, 1),
])
def test_course_results(program, total, redesign):
    report = json.loads((DATA / f"robustness_summary_{program}_O_variants_final.json").read_text())
    assert set(report["transform_jaccard"].values()) == {1.0}
    for labels in report["labels_variant"].values():
        assert len(labels) == total
        assert list(labels.values()).count("TRANSFORM") == redesign
        assert "PRUNE" not in labels.values()


@pytest.mark.parametrize("zh,suffix", [(False, ""), (True, ".zh-CN")])
def test_chart_matches_data(zh, suffix):
    svg = (ROOT / f"docs/assets/task-shifts{suffix}.svg").read_text(encoding="utf-8")
    ElementTree.fromstring(svg)
    assert svg == render(DATA, zh)


def test_local_document_links():
    docs = [*ROOT.glob("README*.md"), *ROOT.glob("docs/*.md"),
            ROOT / "data/README.md", ROOT / "research/README.md"]
    for doc in docs:
        for url in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if not url.startswith(("https://", "http://", "#")):
                assert (doc.parent / url.split("#")[0]).exists(), (doc.name, url)
