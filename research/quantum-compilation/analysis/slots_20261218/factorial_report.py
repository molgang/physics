"""Measured task-cost comparisons for a preregistered 2x2 component experiment."""
import argparse
import json
import math
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--reports", type=Path, required=True)
parser.add_argument("--parent", type=Path, required=True)
parser.add_argument("--out", type=Path, required=True)
args = parser.parse_args()
reference = {"invsqrt": 2076774.233715282, "dqi": 24439463583672.93, "dfthcsos": 3355599588.3155375}
parent = {key: json.loads((args.parent / f"{name}.json").read_text())
          for key, name in (("invsqrt", "inv"), ("dqi", "dqi"), ("dfthcsos", "chem"))}


def project(costs):
    return math.prod(reference[k] / costs[k] for k in reference) ** (1 / 3)


result = {"scope": "local official task costs; not public Kaggle results", "entries": {}}
costs00 = {key: report["score"] for key, report in parent.items()}
result["entries"]["parent"] = {"costs": costs00, "local_projected_score": project(costs00)}
for label in ("VQCC07I", "VQCC08C", "VQCC09IC"):
    path = args.reports / label / "verification.json"
    if not path.exists():
        result["entries"][label] = {"status": "pending"}
        continue
    report = json.loads(path.read_text())
    assert report["all_pass"]
    verifiers = {key: value["result"] for key, value in report["verifiers"].items()}
    costs = {key: r["score"] for key, r in verifiers.items()}
    dqi = verifiers["dqi"]
    assert dqi["circuit_sha256"] == parent["dqi"]["circuit_sha256"]
    same_dqi = all(dqi[k] == parent["dqi"][k] for k in (
        "verified_shots", "value_errors", "phase_errors", "score", "toffoli_count"))
    entry = {"status": "all_official_checks_pass", "costs": costs,
             "dqi_evidence_reused": report["dqi_evidence_reused"],
             "dqi_evidence_source": report["dqi_donor"] or label,
             "local_projected_score": project(costs),
             "local_delta_vs_parent": project(costs) - project(costs00),
             "same_dqi_sample_result_as_parent": same_dqi,
             "task_cost_ratios": {k: costs[k] / costs00[k] for k in reference},
             "public_score": None}
    if same_dqi:
        assert entry["local_delta_vs_parent"] > 0
    else:
        entry["scope_warning"] = "Compare task changes separately; this is not a matched DQI realization."
    result["entries"][label] = entry
entries = result["entries"]
if all("local_projected_score" in entries[x] for x in ("VQCC07I", "VQCC08C", "VQCC09IC")):
    result["log_interaction"] = (
        math.log(entries["VQCC09IC"]["local_projected_score"])
        - math.log(entries["VQCC07I"]["local_projected_score"])
        - math.log(entries["VQCC08C"]["local_projected_score"])
        + math.log(entries["parent"]["local_projected_score"])
    )
args.out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
