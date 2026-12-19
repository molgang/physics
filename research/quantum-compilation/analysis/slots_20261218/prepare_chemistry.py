"""Reconstruct the credited maoxin123 v5 chemistry package without executing source code."""
import argparse
import ast
import base64
import hashlib
import io
import json
import lzma
from pathlib import Path
import zipfile

import numpy as np

parser = argparse.ArgumentParser()
parser.add_argument("--notebook", type=Path, required=True)
parser.add_argument("--bundle", type=Path, required=True)
parser.add_argument("--out", type=Path, required=True)
args = parser.parse_args()
notebook = json.loads(args.notebook.read_text())
source = "".join(notebook["cells"][1]["source"])
tree = ast.parse(source)
assignment = next(n for n in tree.body if isinstance(n, ast.Assign)
                  and any(isinstance(t, ast.Name) and t.id == "D" for t in n.targets))
assert isinstance(assignment.value, ast.Call) and ast.unparse(assignment.value.func) == "json.loads"
payload = json.loads(ast.literal_eval(assignment.value.args[0]))
markdown = "\n".join("".join(c.get("source", [])) for c in notebook["cells"] if c["cell_type"] == "markdown")
assert "Apache" in markdown and "Syed Asad Ali" in markdown
assert hashlib.sha256(args.bundle.read_bytes()).hexdigest() == payload["bundle"]["sha"]
assert args.bundle.stat().st_size == payload["bundle"]["size"]
expected = {f"angle_k_{i}.kmb" for i in range(15)}
assert set(payload["loaders_base"]) | set(payload["loaders_new_sha"]) == expected
assert not set(payload["loaders_base"]) & set(payload["loaders_new_sha"])
assert set(payload["loaders_new_b85"]) == set(payload["loaders_new_sha"])
args.out.mkdir(parents=True, exist_ok=True)
target = args.out / "dfthcsos"
target.mkdir(exist_ok=True)


def sha(data):
    return hashlib.sha256(data).hexdigest()


with zipfile.ZipFile(args.bundle) as z:
    base = z.read("dfthcsos/submission.npz")
    assert sha(base) == payload["base_npz_sha"]
    for name, digest in payload["loaders_base"].items():
        data = z.read("dfthcsos/" + name)
        assert sha(data) == digest
        (target / name).write_bytes(data)
for name, encoded in payload["loaders_new_b85"].items():
    data = lzma.decompress(base64.b85decode(encoded))
    assert sha(data) == payload["loaders_new_sha"][name]
    (target / name).write_bytes(data)
with np.load(io.BytesIO(base), allow_pickle=False) as archive:
    arrays = {key: archive[key].copy() for key in archive.files}
for name, key, dtype in (("U", "u_b85", "<f8"), ("W", "w_b85", "<f8"),
                         ("H2_I", "h2_b85", "<f8"), ("angle_words", "aw_b85", "<i8")):
    packed = np.frombuffer(lzma.decompress(base64.b85decode(payload[key])), dtype=np.uint8)
    assert packed.size == arrays[name].size * 8
    delta = np.ascontiguousarray(packed.reshape(8, -1).T).view("<u8").reshape(-1)
    original = arrays[name].astype(dtype)
    arrays[name] = (original.view("<u8").reshape(-1) ^ delta).view(dtype).reshape(original.shape).copy()
assert sha(b"".join(arrays[name].tobytes() for name in ("U", "W", "H2_I", "angle_words"))) == payload["delta_arrays_sha"]
assert arrays["W"].shape == (9, 127, 45) and arrays["angle_words"].shape == (1219, 75)
for array in arrays.values():
    assert np.isfinite(array).all()
buffer = io.BytesIO()
with zipfile.ZipFile(buffer, "w", zipfile.ZIP_STORED) as z:
    for name, array in arrays.items():
        entry = io.BytesIO()
        np.lib.format.write_array(entry, array, allow_pickle=False)
        z.writestr(zipfile.ZipInfo(name + ".npy", (1980, 1, 1, 0, 0, 0)), entry.getvalue())
(target / "submission.npz").write_bytes(buffer.getvalue())
(args.out / "SOURCE_CREDITS.md").write_text(markdown + "\n")
report = {
    "source": "https://www.kaggle.com/code/maoxin123/qcc-33-632-3-220-ccx-chemistry-loader",
    "source_notebook_sha256": sha(args.notebook.read_bytes()), "source_version_claim": "v5",
    "license": "Apache-2.0 as declared in the inspected notebook", "source_code_executed": False,
    "bundle_sha256": payload["bundle"]["sha"], "base_npz_sha256": payload["base_npz_sha"],
    "combined_arrays_sha256": payload["delta_arrays_sha"],
    "members": {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size} for p in sorted(target.iterdir())},
    "official_verification": "pending", "submitted": False,
}
(args.out / "source_audit.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"members": len(report["members"]), "source_sha": report["source_notebook_sha256"],
                  "combined_arrays_sha": payload["delta_arrays_sha"], "verification": "pending"}, indent=2))
