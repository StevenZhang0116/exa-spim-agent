"""The version of ``segmentation_skeleton_metrics`` whose figures a step of this folder reads.

The capsule fixes the package at ``478aede``. That is ``old``, the default and the folder's standard:
every number of ``candidate/`` and of ``candidate/discovery/`` is of it unless it says otherwise.
``new`` is ``4d3b20a`` (2026-12-08: another merge search and a count of self merges), run beside it
in an environment of its own (``evaluation/run_capsule_latest.py``; ``evaluation/README.md``, "The
newest metric version beside the capsule's").

``run_brain.sh <brain> [old|new]``, ``merge_reach.py --metric`` and ``compare_with_capsule.py
--metric`` take the name, or the first seven characters of its commit, and read both kinds, merge
and split, from the capsule's runs of that version. The files of ``old`` keep their places. Those of
another version lie beside them and never replace one: the capsule's outputs in
``<brain>/<graph>/capsule_<commit>/``, the tables of a brain in ``<brain>/metric_<commit>/`` and the
tables of all brains in ``summary_<commit>.csv`` and ``.md``. A capsule output is read only when its
``run_info.json`` names the version's commit.

``candidate/discovery/`` records the version the same way (2026-12-15). A pack's ``truth/meta.json``
(``build_packs.py --metric``) and a search's ``engine.json`` (``run_search.py``, from its packs) name
the commit as ``metric``; a record from before the entry is of the capsule's own version
(``of_record``). The packs of another version lie beside the evaluator's own, in
``results/visible_<commit>/`` and ``results/hidden_<commit>/``, and ``choose_and_test.py`` refuses a
run whose packs were of another version than those it would be chosen or tested on.

Run as a program it prints what ``run_brain.sh`` needs, on one line: the python of the version's
environment, its script in ``evaluation/`` and the name of the capsule's output folder:

    python candidate/capsule_version.py new
"""
import json
import sys
from pathlib import Path

ENVIRONMENTS = Path("/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs")
PACKAGE = "segmentation_skeleton_metrics"
VERSIONS = {
    "old": {"commit": "478aedeb6c072281f64c611c92e35f0fbde9343a", "environment": "arborist_eval",
            "script": "run_capsule_original.py"},
    "new": {"commit": "4d3b20aa4ddb16c0fff0829b4e96dd116c06cc8d", "environment": "arborist_eval_4d3b20a",
            "script": "run_capsule_latest.py"},
}
DEFAULT = "old"
NAMES = {**{name: name for name in VERSIONS}, **{entry["commit"][:7]: name for name, entry in VERSIONS.items()}}


def add_option(parser):
    parser.add_argument("--metric", default=DEFAULT, choices=list(NAMES),
                        help="the version of segmentation_skeleton_metrics whose capsule runs are read, by name or by "
                             f"the first seven characters of its commit (default {DEFAULT}, the capsule's own)")


def version(name):
    """The entry of a name, or of a commit's first seven characters, with the names of its files."""
    if name not in NAMES:
        sys.exit(f"{name}: not a version of {PACKAGE} known here ({', '.join(NAMES)})")
    name = NAMES[name]
    entry, own = VERSIONS[name], name == DEFAULT
    short = entry["commit"][:7]
    return {"name": name, **entry, "python": ENVIRONMENTS / entry["environment"] / "bin/python",
            "capsule": "capsule" if own else f"capsule_{short}",
            "tables": "" if own else f"metric_{short}",
            "summary": "summary" if own else f"summary_{short}",
            "packs": "" if own else f"_{short}"}


def capsule_of(directory, chosen):
    """The capsule's output folder of one graph (``<brain>/unedited``, ``joined``, ``joined_s50``) for
    a version; stops unless the run in it was made with the version's commit."""
    folder = Path(directory) / chosen["capsule"]
    if not (folder / "run_info.json").exists():
        sys.exit(f"{folder}: no capsule run of {PACKAGE} at {chosen['commit'][:7]} (--metric {chosen['name']})")
    commit = json.loads((folder / "run_info.json").read_text())["capsule"]["packages"][PACKAGE]["commit"]
    if commit != chosen["commit"]:
        sys.exit(f"{folder} was made with {PACKAGE} at {commit}, not at {chosen['commit']} (--metric {chosen['name']})")
    return folder


def tables_of(results, chosen):
    """Where a brain's tables of a version are written: its folder for the capsule's own version, a
    folder inside it for another."""
    folder = Path(results) / chosen["tables"]
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def record_of(chosen):
    """What a written record says of the version: nothing for the capsule's own, the commit of another."""
    return {} if chosen["name"] == DEFAULT else {"metric": chosen["commit"]}


def of_record(record):
    """The commit a record of ``candidate/discovery/`` is of (a pack's ``truth/meta.json``, a run's
    ``engine.json``): its entry ``metric``, or the capsule's own for a record from before the entry."""
    return record.get("metric", VERSIONS[DEFAULT]["commit"])


def of_packs(folders):
    """The one commit the packs in ``folders`` hold the truth of (``of_record`` of each pack's
    ``truth/meta.json``); stops when they are of several."""
    found = {Path(folder).name: of_record(json.loads((Path(folder) / "truth" / "meta.json").read_text())) for folder in folders}
    if len(set(found.values())) != 1:
        sys.exit(f"the packs hold the truth of several versions of {PACKAGE}: "
                 + ", ".join(f"{brain} {commit[:7]}" for brain, commit in found.items()))
    return next(iter(found.values()))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(f"usage: python candidate/capsule_version.py {'|'.join(VERSIONS)}")
    chosen = version(sys.argv[1])
    print(chosen["python"], chosen["script"], chosen["capsule"])
