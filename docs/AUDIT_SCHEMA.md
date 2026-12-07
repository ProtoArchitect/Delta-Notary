<!-- ag-doc:v1|delta|document|#ef8a3c|δ -->
<div>
<p><span style="display:inline-block;width:34px;border-top:2px solid #ef8a3c;"></span>
<code style="font-size:10px;letter-spacing:0.18em">DELTA · NOTARY</code></p>
<p style="font-size:2em;margin:0.35em 0 0"><strong style="font-family:Comfortaa,'Segoe UI',sans-serif">ag<sup style="color:#ef8a3c">δ</sup></strong>
<span style="font-family:Comfortaa,'Segoe UI',sans-serif;font-weight:500;font-size:0.65em"> delta-notary</span>
<span style="font-family:'JetBrains Mono',monospace;font-size:0.35em;letter-spacing:0.12em;color:#6b6972"> · AUDIT SCHEMA</span></p>
<blockquote><p>Commitment Format &amp; Private Snapshot Layout</p></blockquote>
</div>

---
# Audit Schema

## 1. Public Ledger Format (`ledger/hashes.log`)

Each line represents one closed 4H UTC cycle and is strictly append-only:

```text
<UTC_TIMESTAMP> | <SNAPSHOT_SHA256> | <CAS_MERKLE_ROOT> | <EXCHANGE_DATA_SHA256>
```

- **`UTC_TIMESTAMP`:** ISO-8601 UTC bar close (e.g. `2026-12-08T00:00:00Z`).
- **`SNAPSHOT_SHA256`:** Deterministic SHA-256 tree hash of the closed-bar `snapshots/<timestamp>/` directory in `Delta-Audit-Logs`.
- **`CAS_MERKLE_ROOT`:** 384-bit `Cryptographic Audit Seal (CAS)` root emitted by the `Q64.64` core.
- **`EXCHANGE_DATA_SHA256`:** SHA-256 digest of the raw exchange 4H OHLCV + funding snapshot (`market_data/<timestamp>/`) captured at the same bar close.

## 2. Private Archive Structure (`Delta-Audit-Logs`)

To keep source code (`ProtoArchitect/Delta`) clean and separate from live trading history, raw logs are stored in the private `Delta-Audit-Logs` repository using the following hierarchy:

```text
Delta-Audit-Logs/
├── snapshots/
│   └── YYYY-MM-DD_HH00Z/
│       ├── safe/    (equity.csv, trades.csv, summary.json [MF DNC, MSD, L2 TEG])
│       ├── core/
│       └── high/
├── market_data/
│   └── YYYY-MM-DD_HH00Z/
│       └── market_4h_universe.json # Public exchange candles & funding rates at bar close
└── proofs/
    └── YYYY-MM-DD_HH00Z/
        └── cas_seal.json          # 384-bit CAS commitment & metadata
```
