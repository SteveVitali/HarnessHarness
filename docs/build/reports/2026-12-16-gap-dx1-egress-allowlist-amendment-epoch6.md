# `fp-w1-q-x55` egress allowlist: dated amendment, epoch 5 to epoch 6 (2026-12-16)

Evidence class: engineered. An internal record of declared data; no cell has run under it.

REQ-XB-116 (experiments spec §3.5) asks for a dated amendment and a new epoch for any later change of the list. This one opens the agent phase for arm B of GAP-DX1 (REQ-LA-218, Q-L10, ADR-0498).

| | Predecessor | This record |
|---|---|---|
| Record | `2026-11-16-fp-egress-allowlist-freeze-epoch-5.json` | `2026-12-16-gap-dx1-egress-allowlist-freeze-epoch-6.json` |
| Protocol and epoch | `fp-w1-q-x55`, 5 | `fp-w1-q-x55`, 6 |
| List digest | `sha256:e61a6ed9771d506e0606dd7a953ebe49a56dc96d8427d9eb410ae492e7f3b328` | `sha256:5208aca9bd827c1d4b22869311349218e9ee790ddc4a5c99cffda199784ea198` |

- **Added:** one member, `agent_open`. The agent phase may reach any public host on ports 80 and 443. It carries the epoch-5 digest and one extra agent-phase deny, `git.harbor-framework.org`.
- **Unchanged:** the named agent hosts, the verify hosts, the permanent denies (`hub.harborframework.com`, `tbench.ai`) and the withheld list. The verify layer renders to the same bytes as under epoch 5.
- **Scope:** arm B of GAP-DX1 only. Arm A and every earlier result stay under their own epochs. The epoch-5 file is not edited.
- **Not authorized by this record:** any window or spend. Those wait for GATE-G46.

Recompute it offline from the repository root (the committed file adds a final newline):

```sh
cargo run -q -p hharness-runner --bin hh_w1 -- freeze \
  --agent-open-from docs/build/reports/2026-11-16-fp-egress-allowlist-freeze-epoch-5.json \
  --epoch 6 --out /tmp/epoch-6.json
shasum -a 256 -c docs/build/reports/2026-12-16-gap-dx1-egress-allowlist-freeze-epoch-6.sha256
```
