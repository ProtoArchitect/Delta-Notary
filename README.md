<p align="center">
  <img src=".github/assets/top_plaque.svg" width="800" alt="Delta Notary Header" />
</p>

## Purpose

**Delta-Notary** is the public, tamper-evident cryptographic timestamp ledger for **Project Delta** (`CAS` — Cryptographic Audit Seal).

Every 4 hours (aligned with UTC bar closes), an automated anchor process commits the cryptographic digests of our closed-bar portfolio state, execution logs, and exchange market snapshots to this public repository — **without exposing strategy weights, position sizes, symbol allocations, or proprietary source code**.

Anyone — prospective B2B partners, risk officers, or external auditors — can verify against this immutable public git history that no trading record or performance claim was modified retroactively.

---

## Three-Repository Trust Architecture

```
1. ProtoArchitect/Delta             [PRIVATE]  Deterministic Q64.64 engine (MF DNC, MSD, L2 TEG, CAS)
        │
        ▼ (4H UTC bar close)
2. ProtoArchitect/Delta-Audit-Logs  [PRIVATE]  Full 4H snapshots, OKX market data & CAS proofs (NDA / Evaluation)
        │
        ▼ (SHA-256 + 384-bit CAS root only)
3. ProtoArchitect/Delta-Notary      [PUBLIC]   Append-only timestamped commitments (this repository)
```

| Subsystem (Public Nomenclature) | Role in Track Record |
|---|---|
| **`MF DNC`** *(Multi-Factor Delta-Neutral Core)* | Generates deterministic 4H portfolio allocations |
| **`MSD`** *(Macro Sync Damper)* | Scales portfolio risk during cross-asset synchronization stress |
| **`L2 TEG`** *(L2 Toxicity Execution Guard)* | Evaluates 5-level orderbook toxicity prior to order routing |
| **`CAS`** *(Cryptographic Audit Seal)* | Produces the 384-bit state digest anchored in this ledger |

---

## Repository Hierarchy

```
Delta-Notary/
├── .github/
│   ├── assets/top_plaque.svg          # Auriglyph Delta visual header
│   └── REPOSITORY_PASSPORT.md         # Public ledger passport
├── docs/
│   ├── INDEX.md                       # Documentation index
│   ├── AUDIT_SCHEMA.md                # 4H commitment & private log directory schema
│   └── VERIFICATION.md                # Step-by-step auditor verification guide
├── ledger/
│   └── hashes.log                     # Append-only 4H UTC commitment log
├── scripts/
│   └── verify_commitment.py           # Zero-dependency SHA-256 snapshot verifier
├── LICENSE                            # Public verification record & MIT tooling notice
└── README.md
```

---

## Quick Verification (For Auditors & B2B Partners)

1. Request read-only access to the private `Delta-Audit-Logs` repository for your evaluation window.
2. Pick any 4H UTC snapshot and run the standalone verifier:
   ```bash
   python scripts/verify_commitment.py --snapshot <path/to/snapshot_dir> --ledger ledger/hashes.log
   ```
3. Confirm that the computed digest and `CAS` root match the entry already committed in `Delta-Notary` at that exact UTC timestamp.

---

> **Public Verification & Integrity Notice**
> The timestamp commitments, schema definitions, and verification scripts in `Delta-Notary` are publicly readable for independent third-party audit (`MIT` for verification tooling; `CC0-1.0` for public hash records). The underlying Project Delta trading engine, factor weights, and execution source code remain strictly proprietary.
