"""Freeze a staged candidate as exactly 18 byte-verified ZIP members; no submit."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import zipfile

parser = argparse.ArgumentParser()
parser.add_argument("stage", type=Path)
args = parser.parse_args()
stage = args.stage.resolve()
source = json.loads((stage / "manifest.json").read_text())
names = source["members"]
assert len(names) == 18
archive = stage / "submission.zip"
assert not archive.exists(), "Read back the existing frozen archive instead of overwriting it"
observed = {}
with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as z:
    for name in sorted(names):
        path = stage / "candidate" / name
        digest = hashlib.sha256()
        info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        with path.open("rb") as src, z.open(info, "w", force_zip64=True) as dst:
            while block := src.read(1048576):
                digest.update(block)
                dst.write(block)
        observed[name] = digest.hexdigest()
        assert observed[name] == names[name]["sha256"], name
with zipfile.ZipFile(archive) as z:
    assert len(z.namelist()) == 18 and set(z.namelist()) == set(names)
    for name in sorted(names):
        with z.open(name) as f:
            assert hashlib.file_digest(f, "sha256").hexdigest() == names[name]["sha256"], name
with archive.open("rb") as f:
    digest = hashlib.file_digest(f, "sha256").hexdigest()
result = {"label": source["label"], "frozen_utc": datetime.now(timezone.utc).isoformat(),
          "archive_sha256": digest, "archive_bytes": archive.stat().st_size,
          "changed": source["changed"], "members": observed,
          "verification_is_separate": True, "submitted": False}
(stage / "archive_manifest.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
