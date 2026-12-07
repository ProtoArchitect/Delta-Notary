#!/usr/bin/env python3
"""Deterministic SHA-256 directory verifier for Delta-Notary commitments."""

import argparse
import hashlib
from pathlib import Path


def hash_directory(directory: Path) -> str:
    """Compute a deterministic SHA-256 digest over all files in `directory`."""
    hasher = hashlib.sha256()
    files = sorted(p for p in directory.rglob("*") if p.is_file())
    if not files:
        raise ValueError(f"No files found in snapshot directory: {directory}")
    for path in files:
        rel = path.relative_to(directory).as_posix()
        hasher.update(rel.encode("utf-8"))
        hasher.update(b"\x00")
        hasher.update(path.read_bytes())
        hasher.update(b"\x00")
    return hasher.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a Delta-Audit-Logs snapshot against Delta-Notary.")
    parser.add_argument("--snapshot", required=True, type=Path, help="Path to snapshot directory")
    parser.add_argument("--ledger", default=Path("ledger/hashes.log"), type=Path, help="Path to hashes.log")
    args = parser.parse_args()

    digest = hash_directory(args.snapshot)
    lines = [ln.strip() for ln in args.ledger.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]

    matches = [ln for ln in lines if digest in ln]
    if matches:
        print(f"VERIFIED: {digest}")
        for m in matches:
            print(f"  Ledger entry: {m}")
        return 0

    print(f"NOT FOUND: computed SHA-256 = {digest}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
