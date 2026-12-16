"""Run the study in an isolated working directory, leaving the paper intact."""

import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
from importlib.util import find_spec
from pathlib import Path
from tempfile import mkdtemp

SOCS = ("17-2199.08", "49-1011.00", "27-3092.00")
INPUTS = ("adoption_anchors.json", "adoption_scenarios.json", "o_variants_related_occupations.json")


def prepare(root: Path, work: Path) -> None:
    data = work / "data"
    processed = data / "processed"
    processed.mkdir(parents=True)
    (work / "paper/figures").mkdir(parents=True)
    for name in ("onet/db_30_1_text", "curricula"):
        target = data / "raw" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        source = root / "data/raw" / name
        try:
            target.symlink_to(source, target_is_directory=True)
        except OSError:  # Some systems do not permit directory symlinks.
            shutil.copytree(source, target)
    shutil.copy(root / "data/data_dictionary.md", data)
    for name in INPUTS:
        shutil.copy(root / "data/processed" / name, processed)


def task_signature(path: Path) -> list[tuple[str, ...]]:
    with path.open(encoding="utf-8", newline="") as stream:
        return [tuple(row[k] for k in ("task_id", "task_text", "IM", "FR", "w"))
                for row in csv.DictReader(stream)]


def reproduce(root: Path, work: Path, relabel: bool) -> None:
    prepare(root, work)

    def run(module: str, *args: str) -> None:
        print(f"Running {module} {' '.join(args)}", flush=True)
        subprocess.run(
            [sys.executable, "-m", f"occupational_dna.{module}", *args],
            cwd=work, check=True, stdout=subprocess.DEVNULL,
            env={**os.environ, "MPLBACKEND": "Agg", "SC_EMBEDDING_BACKEND": "sentence_transformers"},
        )

    run("onet_triangle_search_all", "--mapping", "strict")
    processed = Path("data/processed")
    search = json.loads((work / processed / "max_area_triangle_strict_sensitivity.json").read_text())
    selected = {p["onet_soc_code"] for p in search["results"][0]["triangle"]}
    if selected != set(SOCS):
        raise ValueError("Selected occupations differ from the three study cases")
    for soc in SOCS:
        run("extract_task_dna", "--soc", soc)
        tasks = processed / f"task_dna_{soc}.csv"
        labels = processed / f"task_dna_{soc}_authoritative_sc.csv"
        if relabel:
            run("relabel_task_dna_authoritative_sc", "--input", str(tasks))
        else:
            if task_signature(work / tasks) != task_signature(root / labels):
                raise ValueError(f"Saved labels no longer match {soc}. Rerun with --relabel.")
            shutil.copy(root / labels, work / labels)
        run("aggregate_authoritative_sc", "--input", str(labels))
    run("adoption_task_share_forecast")
    run("reallocation_metrics_plots")
    run("curriculum_pruner")
    run("recompute_ai_overlap_v2", "--e-low-q", "0.25", "--h-low-q", "0.25",
        "--a-high-q", "0.75", "--a-strict-high-q", "0.90")
    run("o_variants_sensitivity")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    cmd = commands.add_parser("reproduce", help="Run the analysis from the repository root")
    cmd.add_argument("--relabel", action="store_true", help="Recompute semantic labels with MiniLM")
    args = parser.parse_args()
    root = Path.cwd()
    if not (root / "data/raw/onet/db_30_1_text").is_dir():
        parser.error("Run from the occupational-dna repository root with the O*NET snapshot.")
    if args.relabel and find_spec("sentence_transformers") is None:
        parser.error("Use uv run --extra semantic occupational-dna reproduce --relabel")
    (root / "build").mkdir(exist_ok=True)
    work = Path(mkdtemp(prefix="run-", dir=root / "build"))
    print(f"Run directory: {work}", flush=True)
    try:
        reproduce(root, work, args.relabel)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Analysis stopped: {exc}\n")
    print(f"Results: {work / 'data/processed'}")
