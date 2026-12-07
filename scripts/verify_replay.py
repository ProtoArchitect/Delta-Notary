#!/usr/bin/env python3
"""Independent zero-dependency verifier for Project Delta 4.6Y causal replay logs."""

import argparse
import gzip
import hashlib
import json
import struct
from pathlib import Path


def sha256_bytes(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def merkle_root(leaves: list[bytes]) -> bytes:
    if not leaves:
        return b"\x00" * 32
    level = list(leaves)
    while len(level) > 1:
        nxt = []
        for i in range(0, len(level), 2):
            left = level[i]
            right = level[i + 1] if i + 1 < len(level) else level[i]
            nxt.append(sha256_bytes(left + right))
        level = nxt
    return level[0]


def open_chain(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="utf-8")
    return path.open("r", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Project Delta historical causal replay chain.")
    parser.add_argument("--chain", required=True, type=Path, help="Path to replay_chain.jsonl(.gz)")
    parser.add_argument("--manifest", required=True, type=Path, help="Path to manifest.json")
    args = parser.parse_args()

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    expected_root = manifest["replay_merkle_root"]

    prev_prefix: dict[str, bytes] = {}
    prev_state: dict[str, bytes] = {}
    leaves: list[bytes] = []
    count = 0

    with open_chain(args.chain) as f:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            prof = rec["profile"]
            step = int(rec["step"])
            bar_h = bytes.fromhex(rec["bar_hash"])
            pref_h = bytes.fromhex(rec["prefix_hash"])
            sb_h = bytes.fromhex(rec["state_before_hash"])
            sa_h = bytes.fromhex(rec["state_after_hash"])
            wh_h = bytes.fromhex(rec["weights_hash"])

            p_prev = prev_prefix.get(prof, b"\x00" * 32)
            if sha256_bytes(p_prev + bar_h) != pref_h:
                print(f"FAIL prefix_hash continuity at {prof} step={step}")
                return 1

            expected_sb = prev_state.get(prof)
            if expected_sb is not None and expected_sb != sb_h:
                print(f"FAIL state continuity state_after(t-1) != state_before(t) at {prof} step={step}")
                return 1

            prev_prefix[prof] = pref_h
            prev_state[prof] = sa_h

            leaf_in = (
                prof.encode("utf-8")
                + struct.pack("<Q", step)
                + bar_h
                + pref_h
                + sb_h
                + sa_h
                + wh_h
            )
            leaves.append(sha256_bytes(leaf_in))
            count += 1

    computed_root = merkle_root(leaves).hex()
    if computed_root != expected_root:
        print(f"FAIL Merkle root mismatch: computed={computed_root}, expected={expected_root}")
        return 1

    print(f"VERIFIED: {count} causal steps | prefix_hash & state continuity OK | Merkle root = {computed_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
