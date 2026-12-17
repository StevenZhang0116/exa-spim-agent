"""The version of ``segmentation_skeleton_metrics`` whose figures a step of this folder reads.

The capsule fixes the package at ``478aede``. That is ``old``, the capsule's own version (``OWN``):
its files have the names without a commit, and a record that names no version is of it. ``new`` is
``4d3b20a`` (2026-12-08: another merge search and a count of self merges), run beside it in an
environment of its own (``evaluation/run_capsule_latest.py``; ``evaluation/README.md``, "The newest
metric version beside the capsule's").

Since 2026-12-16 ``--metric`` without a value given is ``new`` (``DEFAULT``; the user's request).
Until that day it was ``old``: sections 1 to 5 of ``candidate/README.md`` and every rule search made
until then are of ``old``, and ``--metric old`` gives them again. Only the option's default moved:
no file changed its name or its place, the capsule itself still fixes ``478aede``, and whatever takes
no option reads what it read (the base run of ``run_brain.sh`` and ``prepare_test_brain.sh``, on
which the run of another version stands; ``rule_evaluator.py`` and the scripts of
``candidate/discovery/`` that name no version; a run's own record).

``run_brain.sh <brain> [old|new]``, ``merge_reach.py --metric`` and ``compare_with_capsule.py
--metric`` take the name, or the first seven characters of its commit, and read both kinds, merge
and split, from the capsule's runs of that version. The files of ``old`` keep their places. Those of
another version lie beside them and never replace one: the capsule's outputs in
``<brain>/<graph>/capsule_<commit>/``, the tables of a brain in ``<brain>/metric_<commit>/`` and the
tables of all brains in ``summary_<commit>.csv`` and ``.md``. A capsule output is read only when its
``run_info.json`` names the version's commit. The folder's two figures take the name as well
(``plot_precision_recall.py --metric`` and ``plot_capsule_errors.py --metric``, 2026-12-16) and
write ``figures/<name>_<commit>.png``.

``candidate/discovery/`` records the version the same way (2026-12-15). A pack's ``truth/meta.json``
(``build_packs.py --metric``) and a search's ``engine.json`` (``run_search.py``, from its packs) name
the commit as ``metric``; a record from before the entry is of the capsule's own version
(``of_record``). The packs of another version lie beside the evaluator's own, in
``results/visible_<commit>/`` and ``results/hidden_<commit>/``, and ``choose_and_test.py`` refuses a
run whose packs were of another version than those it would be chosen or tested on.

Which packs the rule search reads is said once, by ``use`` (2026-12-15): it sets ``CANDIDATE_METRIC``
in the environment, by which ``candidate/discovery/rule_evaluator.py`` names the folders of the
packs and of the reference lines (the evaluator cannot import this module: inside a search's
boundary it is the one file of the repository that can be read). A script that starts something
takes ``--metric`` and calls ``use``; a script that reads runs calls ``use_of_runs``, which takes
the version from the runs' ``engine.json`` and stops when they are of several. ``combine_runs.py``,
which takes every run of a kind unless some are named, is told the version with ``--metric`` and
leaves the runs of another out (2026-12-16).

Run as a program it prints what ``run_brain.sh`` needs, on one line: the python of the version's
environment, its script in ``evaluation/`` and the name of the capsule's output folder:

    python candidate/capsule_version.py new
"""
import json
import os
import sys
from pathlib import Path

ENVIRONMENT = "CANDIDATE_METRIC"        # how rule_evaluator.py is told the version: unset or "" for the capsule's own, "_<commit>"
ENVIRONMENTS =Path("/allen/programs/mindscope/workgroups/auto-model/zihan.zhang/exaspim-agent/conda_envs")
PACKAGE = "segmentation_skeleton_metrics"
VERSIONS = {
    "old": {"commit": "478aedeb6c072281f64c611c92e35f0fbde9343a", "environment": "arborist_eval",
            "script": "run_capsule_original.py"},
    "new": {"commit": "4d3b20aa4ddb16c0fff0829b4e96dd116c06cc8d", "environment": "arborist_eval_4d3b20a",
            "script": "run_capsule_latest.py"},
}
OWN = "old"         # the version the capsule fixes: its files have no commit in their names, and a record without one is of it
DEFAULT = "new"     # --metric without a value given (2026-12-16; "old" until then)
NAMES = {**{name: name for name in VERSIONS}, **{entry["commit"][:7]: name for name, entry in VERSIONS.items()}}


def add_option(parser):
    parser.add_argument("--metric", default=DEFAULT, choices=list(NAMES),
                        help="the version of segmentation_skeleton_metrics whose capsule runs are read, by name or by "
                             f"the first seven characters of its commit (default {DEFAULT}, {VERSIONS[DEFAULT]['commit'][:7]}; "
                             f"{OWN} is the capsule's own, {VERSIONS[OWN]['commit'][:7]})")


def version(name):
    """The entry of a name, or of a commit's first seven characters, with the names of its files."""
    if name not in NAMES:
        sys.exit(f"{name}: not a version of {PACKAGE} known here ({', '.join(NAMES)})")
    name = NAMES[name]
    entry, own = VERSIONS[name], name == OWN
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
    return {} if chosen["name"] == OWN else {"metric": chosen["commit"]}


def of_record(record):
    """The commit a record of ``candidate/discovery/`` is of (a pack's ``truth/meta.json``, a run's
    ``engine.json``): its entry ``metric``, or the capsule's own for a record from before the entry."""
    return record.get("metric", VERSIONS[OWN]["commit"])


def of_packs(folders):
    """The one commit the packs in ``folders`` hold the truth of (``of_record`` of each pack's
    ``truth/meta.json``); stops when they are of several."""
    found = {Path(folder).name: of_record(json.loads((Path(folder) / "truth" / "meta.json").read_text())) for folder in folders}
    if len(set(found.values())) != 1:
        sys.exit(f"the packs hold the truth of several versions of {PACKAGE}: "
                 + ", ".join(f"{brain} {commit[:7]}" for brain, commit in found.items()))
    return next(iter(found.values()))


def use(name):
    """From here on ``candidate/discovery/`` reads the packs and the reference lines of this version,
    in this process and in those it starts (``rule_evaluator.of_metric``); returns the version's entry."""
    chosen = version(name)
    os.environ[ENVIRONMENT] = chosen["packs"]
    return chosen


def use_of_runs(runs):
    """``use`` for the version the searches of these runs had (``of_record`` of each run's
    ``engine.json``; a run without the file is of the capsule's own version, and so is the call
    that names no run). Runs of several versions were scored against different merge sites and are
    not read together: stops."""
    found = {}
    for run in runs:
        path = Path(run) / "engine.json"
        found[Path(run).name] = of_record(json.loads(path.read_text()) if path.exists() else {})
    if len(set(found.values())) > 1:
        sys.exit(f"the runs were searched on packs of several versions of {PACKAGE}, whose scores do not compare: "
                 + ", ".join(f"{run} {commit[:7]}" for run, commit in found.items()))
    return use(next(iter(found.values()), VERSIONS[OWN]["commit"])[:7])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(f"usage: python candidate/capsule_version.py {'|'.join(VERSIONS)}")
    chosen = version(sys.argv[1])
    print(chosen["python"], chosen["script"], chosen["capsule"])
