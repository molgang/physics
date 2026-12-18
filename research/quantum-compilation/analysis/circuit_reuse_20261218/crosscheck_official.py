"""Run unchanged official word recovery on node2; emit only hashes and metrics."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import time

os.environ["OPENBLAS_NUM_THREADS"] = "1"
parser = argparse.ArgumentParser()
parser.add_argument("root", type=Path)
args = parser.parse_args()
root = args.root.resolve()
sys.path[:0] = [str(root), str(root / "verifiers")]
import numpy as np
import kickmix
from dfthcsos.scoreinfra.circuits import (
    initial_seed, load_circuits, recover_words_from_circuits, submission_sha256,
)

start = time.perf_counter()
folder = root / "dfthcsos"
circuits = load_circuits(folder)
with np.load(folder / "submission.npz", allow_pickle=False) as data:
    edges = data["tree_edges"].copy()
digest = submission_sha256(circuits, folder / "submission.npz", edges)
words, layout, toffoli = recover_words_from_circuits(
    circuits, num_vectors=1219, num_angles=75, shots_per_address=64,
    seed=initial_seed(digest),
)
local = json.loads((Path(__file__).parent / "results.json").read_text())
members = []
for i, expected in enumerate(local["loaders"]):
    path = folder / expected["file"]
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected["sha256"]
    observed = hashlib.sha256(words[:, 5 * i:5 * i + 5].astype(np.uint8).tobytes()).hexdigest()
    assert observed == expected["valid_word_truth_table_sha256"], (i, observed, expected)
    members.append({"loader": i, "valid_words_sha256": observed, "matches_independent_reader": True})
report = {
    "scope": "unchanged official recover_words_from_circuits; full forward/reverse family; no chemical residual/Lambda recalculation",
    "status": "PASS", "vectors": 1219, "shots_per_address": 64,
    "shots": 1219 * 64, "seed_policy": "default official initial_seed of canonical chemistry submission digest",
    "chemistry_submission_digest": digest,
    "forward_reverse_mean_toffoli": toffoli, "brot": layout.brot,
    "batch_size": layout.batch_size, "members": members,
    "wall_seconds": time.perf_counter() - start,
    "python": sys.version.split()[0], "numpy": np.__version__,
    "hashes": {name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in (
        "kickmix.so", "verifiers/dfthcsos/scoreinfra/circuits.py",
    )},
}
out = Path(__file__).parent / "official_crosscheck.json"
out.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
