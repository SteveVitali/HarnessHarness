# R8.27 release evidence for v0.2.0

R8.27 (claude-code/claude-opus-5-5/subagent) recorded these files on 2026-12-09 as it ran the GATE-G44 release acts. They are the raw reads behind [the v0.2.0 release record](../2026-12-09-v0.2.0-release-record.md); the `act-executed` lines in `docs/build/readouts/GATE-G44.md` are the execution log. Run ledger: `docs/build/runs/R8.27.md`. None of these files holds a credential.

| file | what | result |
|---|---|---|
| `v0.2.0-SHA256SUMS` | the published release's `SHA256SUMS`, from `gh release download v0.2.0 -R SteveVitali/HarnessHarness`, read 2026-12-09T03:06:21Z while the release was a draft | `shasum -a 256 -c` → 4 × OK; byte-equal to the release's file at REL-3 (sha256 `9ab76383…`) |
| `v0.2.0-asset-members.tsv` | every member of the four v0.2.0 archives (`archive`, `member`, `bytes`, `claude_code_hit` verdict); the test is `claude_code_hit` from `scripts/dataset-scan.py`, the same one R8.26 used for v0.1.0 | 4 archives, 36 members (the directory, `hh`, `hh-kernel`, `hh-helper`, `LICENSE-MIT`, `LICENSE-APACHE`, `README.md`, `THIRD_PARTY_NOTICES.md` and `CHANGELOG.md` per archive), 0 hits — DF-R8.21-1's v0.2.0 leg |
| `publish-check-only.log` | `bash scripts/publish-order.sh --check-only --expect-count 50` at the tag checkout, REL-4's precondition read (2026-12-09T05:00:43Z–05:02:55Z; crates.io reads, read-only) | 50 publishable, 5 `publish = false`; verdicts at v0.2.0: 49 `ours-update`, 1 `free`, 0 `already-published` |
| `publish-v0.2.0.log` | REL-4's per-crate publish log (`publish-order.sh --publish`, written to the tag checkout's gitignored `docs/build/logs/publish-v0.2.0-20261209T050316Z.log`, copied unchanged) | 50 `published`, 0 skipped, 0 failed; 14 HTTP 429 waits; 2026-12-09T05:03:26Z–05:22:33Z |
| `post-publish-verify.tsv` | for each crate in publish order: crates.io API status, `versions[]` ∋ 0.2.0, `.cargo_vcs_info.json` sha1 = the tag's commit, `LICENSE-MIT`/`LICENSE-APACHE` packaged, docs.rs `doc_status` (2026-12-09T05:22:39Z–05:23:51Z) | 50 of 50 pass; docs.rs true for 48, false for the two bin-only crates |
