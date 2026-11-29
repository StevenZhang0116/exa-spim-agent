"""Apply the declared candidate rules to a brain's labeled cache and save what they produce.

First step of the question "how good is the present candidate stage". For one brain the merge and
the split candidates are enumerated again from the cache with the rule in force
(``proofreader_evolve/candidate_pools.json``, applied by ``candidate_rules.py``), and each
candidate gets its evaluator label: 1 (an error by the labels), 0 (ground truth can judge the
place and the labels find no error) or empty (ground truth cannot judge it). The rule and the
labels are the ones the evolution runs use; nothing is read from
``proofreader_evolve/feature_tables/`` or from an earlier result, so the tables written here do
not change when those are rebuilt. The label is what a policy is trained and scored on. It is not
this folder's standard for an error, which is what the capsule counts (``compare_with_capsule.py``).

Written to ``candidate/results/<brain>/`` (``results/`` is ignored by Git):

* ``merge_candidates.csv.gz``: one row per candidate node, with its position in world um;
* ``split_candidates.csv.gz``: one row per pair of segments, with the two nodes of its closest
  occurrence and their positions;
* ``gt_merge_sites.csv``: the merge sites the cache records, the source of the merge labels;
* ``candidates.json``: what the tables were computed from (cache file with its SHA-256, rule,
  SHA-256 of ``candidate_rules.py``, commit) and the counts.

The columns ``label``, ``distance_to_nearest_gt_site_um``, ``in_ambiguous_ring``,
``is_merge_creating`` and ``contains_known_merge_segment`` come from ground truth; the others are
read off the fragment graph alone.

Run on a compute node in panda, from the repository root:

    python -u candidate/enumerate_candidates.py --brain 802449
"""
import argparse
import hashlib
import json
import socket
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
RESULTS = Path(__file__).resolve().parent / "results"
sys.path.insert(0, str(REPO / "evaluation"))
sys.path.insert(0, str(REPO))
from export_cache_fragments import load_cache  # noqa: E402
from proofreader_evolve.harness import candidate_pools  # noqa: E402


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--brain", required=True)
    parser.add_argument("--mcl", type=int, default=100)
    parser.add_argument("--out", type=Path, default=None, help="default candidate/results/<brain>")
    return parser.parse_args()


def file_record(path):
    """Path, size, modification time and SHA-256 of a file: what a table was computed from."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 24), b""):
            digest.update(block)
    status = Path(path).stat()
    return {"path": str(path), "bytes": status.st_size,
            "modified": datetime.fromtimestamp(status.st_mtime).astimezone().isoformat(timespec="seconds"),
            "sha256": digest.hexdigest()}


def label_counts(labels):
    labels = np.asarray(labels, dtype=float)
    return {"candidates": int(len(labels)), "judgeable": int(np.isfinite(labels).sum()),
            "label_1": int((labels == 1).sum()), "label_0": int((labels == 0).sum()),
            "not_judgeable": int(np.isnan(labels).sum())}


def neuron_names(rules, gt):
    """``{neuron key of candidate_rules: SWC name}``; a neuron is a connected component of the ground truth."""
    component, names, found = np.asarray(gt.node_component_id), gt.component_id_to_swc_id, {}
    for node, neuron in rules.gt_neuron_membership(gt).items():
        if neuron not in found:
            found[neuron] = str(names[int(component[node])])
    return found


def merge_table(rules, payload, rule):
    """The merge candidates with their labels, the recorded merge sites, and the counts."""
    rows, binary, audit = rules.build_merge_universe(payload, rule)
    labels, definition = rules.three_valued_labels("merge", payload, rows, binary)
    table = pd.DataFrame(rows)
    table["label"] = labels
    sites = pd.DataFrame([{"segment_id": int(site["segment_id"]), "gt_neuron": str(site.get("gt_neuron", "")),
                           "x_um": float(site["xyz"][0]), "y_um": float(site["xyz"][1]), "z_um": float(site["xyz"][2]),
                           "cable_um_to_nearest_candidate": distance}     # inf: none within the claim radius
                          for site, distance in zip(payload.get("gt_merge_sites") or [], audit["site_min_distances"])],
                         columns=["segment_id", "gt_neuron", "x_um", "y_um", "z_um", "cable_um_to_nearest_candidate"])
    counts = {**label_counts(labels), "judgeable_definition": definition,
              "by_family": {family: label_counts(labels[(table["candidate_family"] == family).to_numpy()])
                            for family in (rules.JUNCTION, rules.TIP_TO_SHAFT)},
              "rule_audit": {key: value for key, value in rules.merge_audit(audit, rows, binary, rule).items()
                             if key != "site_provenance"}}
    return table, sites, counts


def split_table(rules, payload, rule, names):
    """The split candidates with their labels and the counts. A row keeps the two nodes of its
    closest occurrence; the other occurrences are counted, not listed. ``named_by`` holds the
    ground-truth neurons that put the two segments next to each other (empty unless labeled 1)."""
    rows, binary = rules.build_split_universe(payload, rule)
    labels, definition = rules.three_valued_labels("split", payload, rows, binary)
    table = pd.DataFrame([{key: value for key, value in row.items() if key != "occurrences"} for row in rows])
    table["n_occurrences"] = [len(row["occurrences"]) for row in rows]
    xyz = np.asarray(payload["fragments_graph"].node_xyz, dtype=float)
    for side in ("a", "b"):
        position = xyz[table[f"node_id_{side}"].to_numpy(dtype=np.int64)]
        for axis, name in enumerate("xyz"):
            table[f"{name}_{side}_um"] = position[:, axis]
    named = {}
    for neuron, pair in rules.split_truth(payload):
        named.setdefault(pair, set()).add(names[neuron])
    table["named_by"] = [";".join(sorted(named.get(pair, ())))
                         for pair in zip(table["segment_id_a"].tolist(), table["segment_id_b"].tolist())]
    table["label"] = labels
    counts = {**label_counts(labels), "judgeable_definition": definition,
              "rule_audit": rules.split_audit(payload, rows, binary)}
    return table, counts


def main():
    options = parse_args()
    out = options.out or RESULTS / options.brain
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    cache, payload = load_cache(options.brain, options.mcl)
    rules, policies = candidate_pools.rules(), candidate_pools.load_pool_policies()
    graph, gt = payload["fragments_graph"], payload["gt_graph"]
    names = neuron_names(rules, gt)
    record = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"), "host": socket.gethostname(),
        "commit": subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True,
                                 text=True).stdout.strip(),
        "brain": options.brain, "cache": file_record(cache),
        "cache_fields": {"min_cable_length_um": payload.get("min_cable_length"),
                         "node_spacing_um": payload.get("node_spacing"),
                         "anisotropy": list(payload.get("anisotropy", [])),
                         "gt_label_policy": payload.get("gt_label_policy"),
                         "fragments_path": payload.get("fragments_path"), "gt_path": payload.get("gt_path")},
        "graph": {"fragment_nodes": int(graph.number_of_nodes()),
                  "fragment_components": len(graph.component_id_to_swc_id),
                  "gt_nodes": int(gt.number_of_nodes()), "gt_neurons": len(names),
                  "gt_neuron_names": sorted(names.values()),
                  "gt_merge_sites": len(payload.get("gt_merge_sites") or [])},
        "rules": {"module": str(candidate_pools.RULES_PATH), "sha256": candidate_pools.rules_sha256(),
                  "version": rules.RULES_VERSION, "declared_in": str(candidate_pools.POLICY_PATH),
                  "merge": policies["merge"], "split": policies["split"]},
    }

    step = time.time()
    table, sites, record["merge"] = merge_table(rules, payload, policies["merge"])
    table.to_csv(out / "merge_candidates.csv.gz", index=False)
    sites.to_csv(out / "gt_merge_sites.csv", index=False)
    print(f"merge: {record['merge']['candidates']:,} candidates, {record['merge']['judgeable']:,} judgeable, "
          f"{record['merge']['label_1']:,} labeled 1 ({time.time() - step:.0f} s)", flush=True)

    step = time.time()
    table, record["split"] = split_table(rules, payload, policies["split"], names)
    table.to_csv(out / "split_candidates.csv.gz", index=False)
    print(f"split: {record['split']['candidates']:,} candidates, {record['split']['judgeable']:,} judgeable, "
          f"{record['split']['label_1']:,} labeled 1 ({time.time() - step:.0f} s)", flush=True)

    record["seconds"] = round(time.time() - started)
    (out / "candidates.json").write_text(json.dumps(record, indent=2, default=str))
    print(f"written to {out} in {record['seconds']} s", flush=True)


if __name__ == "__main__":
    main()
