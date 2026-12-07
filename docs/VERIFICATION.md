<!-- ag-doc:v1|delta|document|#ef8a3c|δ -->
<div>
<p><span style="display:inline-block;width:34px;border-top:2px solid #ef8a3c;"></span>
<code style="font-size:10px;letter-spacing:0.18em">DELTA · NOTARY</code></p>
<p style="font-size:2em;margin:0.35em 0 0"><strong style="font-family:Comfortaa,'Segoe UI',sans-serif">ag<sup style="color:#ef8a3c">δ</sup></strong>
<span style="font-family:Comfortaa,'Segoe UI',sans-serif;font-weight:500;font-size:0.65em"> delta-notary</span>
<span style="font-family:'JetBrains Mono',monospace;font-size:0.35em;letter-spacing:0.12em;color:#6b6972"> · VERIFICATION</span></p>
<blockquote><p>Independent Third-Party Verification Protocol</p></blockquote>
</div>

---
# Auditor Verification Guide

## Why Two Repositories Prevent Retroactive Editing
Private git repositories allow history rewrites (`git push --force`) before access is granted. By anchoring every 4H digest into this **public, append-only** `Delta-Notary` repository at the exact time each bar closes:

1. **Public timestamps cannot be backdated** without rewriting public git commits already observed by external mirrors and webhooks.
2. **Confidentiality is preserved** until NDA / evaluation: only SHA-256 digests and `CAS` roots are published here.

## Verification Steps

1. Clone `Delta-Notary` (public) and `Delta-Audit-Logs` (private evaluation access).
2. Choose any 4H timestamp `T` (for example `2026-12-08T00:00:00Z`).
3. Run the deterministic verifier:
   ```bash
   python scripts/verify_commitment.py \
     --snapshot ../Delta-Audit-Logs/snapshots/2026-12-08_0000Z \
     --ledger ledger/hashes.log
   ```
4. Cross-check `market_data/2026-12-08_0000Z/market_4h_universe.json` directly against the venue's public historical candle &amp; funding APIs to verify that execution prices and funding rates match the live exchange feed to the exact tick.
