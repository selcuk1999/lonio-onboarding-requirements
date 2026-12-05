#!/usr/bin/env python3
"""
Stage 0 — fingerprint file-based sources (screenshots, PDFs) so that a changed source is detected.
  python3 pipeline/ingest/snapshot_files.py sources/raw/S2-pension-portal sources/S2-pension-portal
Writes <out>/snapshot.meta with one sha256 per file.
"""
import hashlib, json, sys, pathlib, datetime
raw, out = map(pathlib.Path, sys.argv[1:3])
files = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(raw.iterdir()) if p.is_file()}
out.mkdir(parents=True, exist_ok=True)
(out / "snapshot.meta").write_text(json.dumps({"source": str(raw), "files": files,
    "ingested_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}, indent=2) + "\n")
print(f"{len(files)} files fingerprinted -> {out/'snapshot.meta'}")
