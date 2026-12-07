<!-- ag-doc:v1|delta|document|#ef8a3c|δ -->
<div>
<p><span style="display:inline-block;width:34px;border-top:2px solid #ef8a3c;"></span>
<code style="font-size:10px;letter-spacing:0.18em">DELTA · NOTARY</code></p>
<p style="font-size:2em;margin:0.35em 0 0"><strong style="font-family:Comfortaa,'Segoe UI',sans-serif">ag<sup style="color:#ef8a3c">δ</sup></strong>
<span style="font-family:Comfortaa,'Segoe UI',sans-serif;font-weight:500;font-size:0.65em"> delta-notary</span>
<span style="font-family:'JetBrains Mono',monospace;font-size:0.35em;letter-spacing:0.12em;color:#6b6972"> · REPLAY PROOF</span></p>
<blockquote><p>4.6-Year Causal Verifiable Replay Protocol</p></blockquote>
</div>

---
# Causal Verifiable Replay Proof (`2022-03 .. 2026-10`)

Alongside the live 4H notary chain, **Delta-Notary** anchors the cryptographic Merkle root of our full 4.6-year (`10,170` 4H bars × `3` profiles = `30,510` steps) causal streaming replay stored in private `Delta-Audit-Logs/historical_replay/`.

## What the Replay Chain Guarantees
Each step record in `replay_chain.jsonl.gz` binds:
- `bar_hash` — canonical SHA-256 of the closed 4H universe bar `t`
- `prefix_hash` — causal chain `SHA256(prefix_hash(t-1) || bar_hash(t))` proving step `t` depends strictly on `0..=t`
- `state_before_hash` / `state_after_hash` — continuous hash-chaining (`state_after(t-1) == state_before(t)`)
- `weights_hash` — SHA-256 commitment of the deterministic `Q64.64` portfolio weights (without exposing allocations)
- `cas_merkle_root` — 384-bit `Cryptographic Audit Seal (CAS)`

## Two Honest Boundaries
1. **Integrity &amp; Causality vs. Independent Recomputation:** External auditors can verify hash-chaining, state continuity, dataset hash, and Merkle inclusion without proprietary source code; full weight recomputation requires NDA evaluation access to `ProtoArchitect/Delta`.
2. **Historical Causality vs. Live Execution:** This proof verifies zero look-ahead bias across historical data (`0` bit mismatches under physical `0..=t` truncation); live exchange execution slippage is tracked separately on the live 4H forward feed.

## Verifier Command
```bash
python scripts/verify_replay.py \
  --chain ../Delta-Audit-Logs/historical_replay/replay_chain.jsonl.gz \
  --manifest ../Delta-Audit-Logs/historical_replay/manifest.json
```
