# Round 8 — REQ-L coverage register (exact supplemental ownership)

**Status:** decomposition (O4 author pass, `decompose-spec mode=extend`) with the Phase-4 fold-back applied 2026-11-30: the fresh-context [split review](2026-11-30_round8-split-review.md) (SR-01…SR-23) is dispositioned in the [decomposition record](2026-11-30_round8-decomposition.md#phase-4-review-record) and the operator rulings OQ-1…OQ-4 are recorded; every primary owner is unchanged; GATE-G40 is pending. It carries no implementation, publication or execution evidence. Written 2026-11-30T02:11:22Z with the [decomposition record](2026-11-30_round8-decomposition.md). Supplement: [`docs/launch-spec.md`](../../launch-spec.md), canonical v1.0 (Q-L74), sha256 `326d89f3c24b6323a3a7bfe273768d9dc4320532aa6b5efc87e653b89bf10565`; pattern `REQ-L[A-H]-[0-9]+` (a third supplement; no mixed matcher). The id source is spec Appendix A (REQ-LH-026). The machine-readable companion is [`2026-11-30_round8-coverage.json`](2026-11-30_round8-coverage.json) (schema `hh-supplement-plan/1`, `round: 8`; the Round-6 field set plus `verify_at`, `owner_note`, `target_primary`, `spec_row_sha256`, `dx1_dependent` and, from the Phase-4 fold-back, `build_contributors`). R8.1 builds the guard's register legs over this file.

There are **522** candidates (474 note candidates + 48 program ids): **446 adopted** and **76 merged-with**. Every id has exactly one primary owner row: **0 unowned, 0 double-owned**, across 52 owner rows. 46 ids carry 50 verify legs (`verify_at`). 16 ids are GAP-DX1-dependent.

## Owner rules

- R1 primary = the spec Appendix A owner unit, verbatim (note 57 Part 8.2 for the 474 note ids; O1 for the 48 REQ-LH ids; O2 RV-18 re-owned five to the capstones)
- R2 a merged-with alias keeps its own Appendix A owner and hook; its literal predicate is retained at its target (spec §0.3); target_primary records the target's owner where it differs
- R3 a gate or HUMAN marker owns an id only where Appendix A assigns it; the marker's readout discharges it
- R4 verify_at legs (spec §0.5, RV-02) are evidence rows, never dispatch dependencies; the owner passes on its build leg alone; CAP8.1 checks each verify leg passed or routed (REQ-LH-026, REQ-LH-037)
- R5 GAP-DX1-dependent ids (dx1_dependent) are routed by CAP8.2 as not_run{operator_declined} with owner and trigger if GATE-G46 records a decline — routed, never satisfied

## Counts

| family | ids | adopted | merged-with |
|---|---|---|---|
| LA | 64 | 51 | 13 |
| LB | 158 | 150 | 8 |
| LC | 111 | 85 | 26 |
| LD | 75 | 49 | 26 |
| LE | 66 | 63 | 3 |
| LH | 48 | 48 | 0 |
| **total** | **522** | **446** | **76** |

| owner kind | ids |
|---|---|
| capstone | 8 |
| gate | 29 |
| human | 6 |
| skeleton | 0 |
| ticket | 479 |

2026-12-21T18:08:43Z: R8.36 (the one skeleton owner, REQ-LH-043) fleshed to a ticket under GATE-G46 PASSED; its `primary_kind` and these counts moved from skeleton 1 / ticket 478 (the R6.44 precedent, 8df2ca4f). No owner changed.

## Merged-with aliases owned at a row other than their target's owner

Appendix A assigns these aliases their own owner row (the row whose surface carries the alias's own hook). The Round-6 register rule "an alias inherits its target's owner" does not hold for them; R8.1's alias legs read `primary` and `target_primary` separately (confirmed by the Phase-4 split review, §2 item 1; R8.1 AC-12 enforces it — SR-21).

| alias | target | alias owner | target owner |
|---|---|---|---|
| REQ-LA-003 | REQ-LB-105 | R8.14 | R8.10 |
| REQ-LA-005 | REQ-LB-106 | R8.14 | R8.10 |
| REQ-LA-011 | REQ-LB-314 | R8.2 | R8.9 |
| REQ-LA-013 | REQ-LB-134 | R8.12 | R8.10 |
| REQ-LA-207 | REQ-LB-339 | R8.16 | R8.17 |
| REQ-LC-004 | REQ-LC-206 | R8.19 | R8.24 |
| REQ-LC-010 | REQ-LC-121 | R8.6 | R8.7 |
| REQ-LC-023 | REQ-LC-232 | R8.7 | R8.31 |
| REQ-LC-024 | REQ-LC-254 | R8.27 | R8.19 |
| REQ-LC-028 | REQ-LH-002 | R8.1 | GATE-G40 |
| REQ-LC-209 | REQ-LE-118 | R8.19 | R8.12 |
| REQ-LC-229 | REQ-LE-110 | R8.24 | R8.29 |
| REQ-LC-230 | REQ-LE-107 | R8.28 | R8.29 |
| REQ-LD-020 | REQ-LD-121 | R8.26 | R8.5 |
| REQ-LD-031 | REQ-LD-133 | R8.25 | R8.27 |

## Owner index

| owner row | file | ids (adopted; merged-with alias marked →target) |
|---|---|---|
| GATE-G40 (16) | 345_GATE-G40__bootstrap.md | REQ-LC-120, REQ-LC-253, REQ-LD-156, REQ-LD-170, REQ-LE-138, REQ-LE-148, REQ-LH-001, REQ-LH-002, REQ-LH-007, REQ-LH-010, REQ-LH-011, REQ-LH-024, REQ-LH-027, REQ-LH-032, REQ-LH-036, REQ-LH-046 |
| R8.1 (9) | 346_R8.1__guard-l.md | REQ-LC-027, REQ-LC-028 →REQ-LH-002, REQ-LD-150, REQ-LH-003, REQ-LH-004, REQ-LH-005, REQ-LH-006, REQ-LH-012, REQ-LH-026 |
| R8.2 (7) | 347_R8.2__record-corrections.md | REQ-LA-010 →REQ-LB-310, REQ-LA-011 →REQ-LB-314, REQ-LB-305, REQ-LB-310, REQ-LB-326, REQ-LB-328, REQ-LE-001 |
| R8.3 (6) | 348_R8.3__secret-legal-hygiene.md | REQ-LE-004, REQ-LE-006, REQ-LE-011, REQ-LE-015, REQ-LE-017, REQ-LE-018 |
| R8.4 (24) | 349_R8.4__cli-help-discovery.md | REQ-LD-001 →REQ-LD-101, REQ-LD-002 →REQ-LD-102, REQ-LD-003 →REQ-LD-101, REQ-LD-004 →REQ-LD-107, REQ-LD-005 →REQ-LD-108, REQ-LD-006 →REQ-LD-109, REQ-LD-007 →REQ-LD-113, REQ-LD-008 →REQ-LD-112, REQ-LD-009 →REQ-LD-110, REQ-LD-101, REQ-LD-102, REQ-LD-103, REQ-LD-104, REQ-LD-105, REQ-LD-106, REQ-LD-107, REQ-LD-108, REQ-LD-109, REQ-LD-110, REQ-LD-112, REQ-LD-113, REQ-LD-114, REQ-LD-115, REQ-LD-116 |
| R8.5 (20) | 350_R8.5__release-tooling.md | REQ-LD-022 →REQ-LD-126, REQ-LD-024 →REQ-LD-130, REQ-LD-025 →REQ-LD-123, REQ-LD-028 →REQ-LD-135, REQ-LD-029 →REQ-LD-132, REQ-LD-040 →REQ-LD-125, REQ-LD-041 →REQ-LD-124, REQ-LD-120, REQ-LD-121, REQ-LD-123, REQ-LD-124, REQ-LD-125, REQ-LD-126, REQ-LD-127, REQ-LD-130, REQ-LD-131, REQ-LD-132, REQ-LD-135, REQ-LD-139, REQ-LH-041 |
| R8.6 (9) | 351_R8.6__relocation-machinery.md | REQ-LC-008 →REQ-LC-105, REQ-LC-010 →REQ-LC-121, REQ-LC-104, REQ-LC-105, REQ-LC-106, REQ-LC-107, REQ-LC-108, REQ-LC-113, REQ-LC-123 |
| R8.7 (26) | 352_R8.7__docs-move.md | REQ-LC-005 →REQ-LC-116, REQ-LC-006 →REQ-LC-117, REQ-LC-007 →REQ-LC-102, REQ-LC-009 →REQ-LC-109, REQ-LC-011 →REQ-LC-111, REQ-LC-012 →REQ-LC-114, REQ-LC-013 →REQ-LC-118, REQ-LC-014, REQ-LC-023 →REQ-LC-232, REQ-LC-101, REQ-LC-102, REQ-LC-103, REQ-LC-109, REQ-LC-110, REQ-LC-111, REQ-LC-112, REQ-LC-114, REQ-LC-115, REQ-LC-116, REQ-LC-117, REQ-LC-118, REQ-LC-121, REQ-LC-122, REQ-LC-124, REQ-LC-125, REQ-LH-023 |
| R8.8 (17) | 353_R8.8__site-ci-hardening.md | REQ-LA-006 →REQ-LB-007, REQ-LB-001, REQ-LB-002, REQ-LB-003, REQ-LB-004, REQ-LB-005, REQ-LB-006, REQ-LB-007, REQ-LB-008, REQ-LB-010, REQ-LB-011, REQ-LB-017, REQ-LB-018, REQ-LB-019, REQ-LB-020, REQ-LB-022, REQ-LB-026 |
| R8.9 (16) | 354_R8.9__publication-units.md | REQ-LB-021 →REQ-LB-337, REQ-LB-311, REQ-LB-312, REQ-LB-313, REQ-LB-314, REQ-LB-315, REQ-LB-316, REQ-LB-317, REQ-LB-320, REQ-LB-329, REQ-LB-330, REQ-LB-336, REQ-LB-337, REQ-LB-340, REQ-LH-021, REQ-LH-034 |
| R8.10 (34) | 355_R8.10__plain-language-1.md | REQ-LA-004, REQ-LA-007, REQ-LA-008, REQ-LA-009, REQ-LA-012 →REQ-LB-131, REQ-LA-014, REQ-LA-015, REQ-LA-017, REQ-LA-113, REQ-LA-226, REQ-LB-023, REQ-LB-024 →REQ-LB-107, REQ-LB-101, REQ-LB-102, REQ-LB-103, REQ-LB-104, REQ-LB-105, REQ-LB-106, REQ-LB-107, REQ-LB-108, REQ-LB-109, REQ-LB-110, REQ-LB-111, REQ-LB-112, REQ-LB-113, REQ-LB-114, REQ-LB-127, REQ-LB-130, REQ-LB-131, REQ-LB-132, REQ-LB-133, REQ-LB-134, REQ-LB-135, REQ-LB-137 |
| R8.11 (17) | 356_R8.11__plain-language-2.md | REQ-LA-016, REQ-LB-009 →REQ-LB-115, REQ-LB-115, REQ-LB-116, REQ-LB-117, REQ-LB-118, REQ-LB-119, REQ-LB-120, REQ-LB-121, REQ-LB-122, REQ-LB-123, REQ-LB-124, REQ-LB-125, REQ-LB-126, REQ-LB-128, REQ-LB-138, REQ-LH-022 |
| R8.12 (19) | 357_R8.12__claims-trace.md | REQ-LA-001, REQ-LA-013 →REQ-LB-134, REQ-LA-018 →REQ-LE-116, REQ-LE-002 →REQ-LE-113, REQ-LE-111, REQ-LE-112, REQ-LE-113, REQ-LE-114, REQ-LE-115, REQ-LE-116, REQ-LE-117, REQ-LE-118, REQ-LE-119, REQ-LE-120, REQ-LE-121, REQ-LE-122, REQ-LE-123, REQ-LE-124, REQ-LH-044 |
| R8.13 (16) | 358_R8.13__chart-kit.md | REQ-LB-013 →REQ-LB-210, REQ-LB-210, REQ-LB-211, REQ-LB-212, REQ-LB-213, REQ-LB-214, REQ-LB-215, REQ-LB-216, REQ-LB-218, REQ-LB-219, REQ-LB-220, REQ-LB-221, REQ-LB-222, REQ-LB-239, REQ-LB-240, REQ-LB-241 |
| R8.14 (12) | 359_R8.14__phase-pages.md | REQ-LA-003 →REQ-LB-105, REQ-LA-005 →REQ-LB-106, REQ-LB-136, REQ-LB-204, REQ-LB-223, REQ-LB-224, REQ-LB-227, REQ-LB-228, REQ-LB-229, REQ-LB-230, REQ-LB-234, REQ-LB-236 |
| R8.15 (19) | 360_R8.15__home-ia-meta.md | REQ-LB-014 →REQ-LB-243, REQ-LB-015, REQ-LB-025, REQ-LB-129, REQ-LB-201, REQ-LB-202, REQ-LB-203, REQ-LB-205, REQ-LB-206, REQ-LB-207, REQ-LB-208, REQ-LB-209, REQ-LB-238, REQ-LB-243, REQ-LB-244, REQ-LB-245, REQ-LB-248, REQ-LE-008, REQ-LE-010 |
| R8.16 (34) | 361_R8.16__external-gap-records.md | REQ-LA-101, REQ-LA-102, REQ-LA-103, REQ-LA-104, REQ-LA-105, REQ-LA-106, REQ-LA-107, REQ-LA-108, REQ-LA-109, REQ-LA-111, REQ-LA-114 →REQ-LE-013, REQ-LA-115 →REQ-LB-325, REQ-LA-116, REQ-LA-201, REQ-LA-202, REQ-LA-203, REQ-LA-204, REQ-LA-205, REQ-LA-206, REQ-LA-207 →REQ-LB-339, REQ-LA-208, REQ-LA-209, REQ-LA-210, REQ-LA-211, REQ-LA-212, REQ-LA-213, REQ-LA-214, REQ-LA-215, REQ-LB-306, REQ-LB-307, REQ-LB-325, REQ-LB-341, REQ-LB-342, REQ-LE-013 |
| R8.17 (21) | 362_R8.17__external-spend-renders.md | REQ-LA-002 →REQ-LB-303, REQ-LA-110, REQ-LA-112, REQ-LA-230 →REQ-LB-322, REQ-LB-012 →REQ-LB-232, REQ-LB-217, REQ-LB-225 →REQ-LB-303, REQ-LB-226, REQ-LB-231, REQ-LB-232, REQ-LB-233, REQ-LB-235, REQ-LB-237, REQ-LB-249, REQ-LB-250, REQ-LB-251, REQ-LB-303, REQ-LB-304, REQ-LB-322, REQ-LB-338, REQ-LB-339 |
| R8.18 (2) | 363_R8.18__review-run-1.md | REQ-LB-246, REQ-LB-247 |
| GATE-G41 (1) | 364_GATE-G41__mock-review.md | REQ-LB-242 |
| R8.19 (34) | 365_R8.19__reader-docs-machinery.md | REQ-LC-004 →REQ-LC-206, REQ-LC-015 →REQ-LC-216, REQ-LC-016 →REQ-LC-255, REQ-LC-017 →REQ-LC-243, REQ-LC-018, REQ-LC-019 →REQ-LC-256, REQ-LC-020, REQ-LC-021, REQ-LC-022 →REQ-LC-240, REQ-LC-025, REQ-LC-203, REQ-LC-204, REQ-LC-209 →REQ-LE-118, REQ-LC-216, REQ-LC-217, REQ-LC-218, REQ-LC-219, REQ-LC-225, REQ-LC-231, REQ-LC-237, REQ-LC-239, REQ-LC-240, REQ-LC-241, REQ-LC-242, REQ-LC-243, REQ-LC-244, REQ-LC-245, REQ-LC-246, REQ-LC-254, REQ-LC-255, REQ-LC-256, REQ-LC-257, REQ-LC-258, REQ-LE-014 |
| R8.20 (12) | 366_R8.20__concepts-tutorial.md | REQ-LC-026 →REQ-LC-234, REQ-LC-213, REQ-LC-220, REQ-LC-221, REQ-LC-222, REQ-LC-223, REQ-LC-224, REQ-LC-228, REQ-LC-234, REQ-LC-235, REQ-LC-236, REQ-LC-238 |
| R8.21 (10) | 367_R8.21__dataset-scan-card.md | REQ-LB-016 →REQ-LB-332, REQ-LB-331, REQ-LB-332, REQ-LB-333, REQ-LB-334, REQ-LB-335, REQ-LE-005 →REQ-LB-331, REQ-LE-007, REQ-LE-009, REQ-LE-012 →REQ-LB-332 |
| GATE-G42 (1) | 368_GATE-G42__dataset-acts.md | REQ-LH-035 |
| R8.22 (3) | 369_R8.22__lp1-prep.md | REQ-LB-321, REQ-LB-327, REQ-LB-343 |
| GATE-G43 (1) | 370_GATE-G43__lp1-publication.md | REQ-LB-318 |
| R8.23 (4) | 371_R8.23__lp1-landing.md | REQ-LB-301, REQ-LB-302, REQ-LB-319, REQ-LB-324 |
| R8.24 (16) | 372_R8.24__readme-faq.md | REQ-LC-001 →REQ-LC-201, REQ-LC-002, REQ-LC-003 →REQ-LC-205, REQ-LC-201, REQ-LC-202, REQ-LC-205, REQ-LC-206, REQ-LC-208, REQ-LC-210, REQ-LC-211, REQ-LC-212, REQ-LC-214 →REQ-LC-201, REQ-LC-215, REQ-LC-229 →REQ-LE-110, REQ-LC-233, REQ-LD-010 |
| R8.25 (10) | 373_R8.25__changelog-gh-drafts.md | REQ-LC-247, REQ-LC-248, REQ-LD-030 →REQ-LD-134, REQ-LD-031 →REQ-LD-133, REQ-LD-044 →REQ-LD-155, REQ-LD-045, REQ-LD-134, REQ-LD-155, REQ-LE-016, REQ-LE-141 |
| R8.26 (5) | 374_R8.26__version-bump.md | REQ-LD-020 →REQ-LD-121, REQ-LD-021 →REQ-LD-122, REQ-LD-023 →REQ-LD-128, REQ-LD-122, REQ-LD-128 |
| HUMAN-H22 (1) | 375_HUMAN-H22__merge-checkpoint-1.md | REQ-LH-047 |
| GATE-G44 (1) | 376_GATE-G44__external-acts.md | REQ-LH-040 |
| R8.27 (19) | 377_R8.27__execute-acts.md | REQ-LC-024 →REQ-LC-254, REQ-LC-207, REQ-LD-026 →REQ-LD-129, REQ-LD-027 →REQ-LD-137, REQ-LD-032, REQ-LD-042 →REQ-LD-151, REQ-LD-043 →REQ-LD-153, REQ-LD-129, REQ-LD-133, REQ-LD-136, REQ-LD-137, REQ-LD-138, REQ-LD-151, REQ-LD-152, REQ-LD-153, REQ-LD-154, REQ-LD-157, REQ-LD-158, REQ-LH-042 |
| R8.28 (3) | 378_R8.28__reproduce-writeup.md | REQ-LC-226, REQ-LC-227, REQ-LC-230 →REQ-LE-107 |
| R8.29 (14) | 379_R8.29__launch-kit.md | REQ-LD-011, REQ-LE-101, REQ-LE-102, REQ-LE-103, REQ-LE-104, REQ-LE-105, REQ-LE-106, REQ-LE-107, REQ-LE-108, REQ-LE-110, REQ-LE-128, REQ-LE-129, REQ-LE-143, REQ-LE-145 |
| R8.30 (4) | 380_R8.30__launch-files-relocation.md | REQ-LC-119, REQ-LH-020, REQ-LH-038, REQ-LH-039 |
| R8.31 (4) | 381_R8.31__closing-docs-refresh.md | REQ-LC-232, REQ-LC-251, REQ-LC-252, REQ-LH-030 |
| HUMAN-H23 (0) | 382_HUMAN-H23__merge-checkpoint-2.md | — (none) |
| R8.32 (13) | 383_R8.32__launch-acceptance.md | REQ-LC-249 →REQ-LE-125, REQ-LE-003, REQ-LE-125, REQ-LE-126, REQ-LE-127, REQ-LE-130, REQ-LE-131, REQ-LE-132, REQ-LE-133, REQ-LE-136, REQ-LH-019, REQ-LH-029, REQ-LH-045 |
| HUMAN-H24 (1) | 384_HUMAN-H24__pre-launch-acts.md | REQ-LE-109 |
| GATE-G45 (5) | 385_GATE-G45__launch.md | REQ-LC-250, REQ-LE-134, REQ-LE-135, REQ-LE-139, REQ-LH-016 |
| HUMAN-H25 (3) | 386_HUMAN-H25__posts-triage.md | REQ-LE-137, REQ-LE-142, REQ-LE-144 |
| R8.33 (5) | 387_R8.33__day7-closeout.md | REQ-LE-140, REQ-LE-146, REQ-LE-147, REQ-LH-017, REQ-LH-031 |
| R8.34 (5) | 388_R8.34__dx1-machinery-1.md | REQ-LA-218, REQ-LA-219, REQ-LA-222, REQ-LA-223, REQ-LA-228 |
| R8.35 (7) | 389_R8.35__dx1-machinery-2.md | REQ-LA-216, REQ-LA-217, REQ-LA-220, REQ-LA-221, REQ-LA-224, REQ-LB-308, REQ-LB-309 |
| HUMAN-H26 (0) | 390_HUMAN-H26__dx1-accounts.md | — (none) |
| GATE-G46 (2) | 391_GATE-G46__dx1-spend.md | REQ-LA-225, REQ-LH-013 |
| R8.36 (1) | 392_R8.36__dx1-window.md | REQ-LH-043 |
| HUMAN-H27 (0) | 393_HUMAN-H27__dx1-integrity.md | — (none) |
| R8.37 (2) | 394_R8.37__dx1-fold.md | REQ-LA-227, REQ-LA-229 |
| GATE-G47 (1) | 395_GATE-G47__lp2-publication.md | REQ-LB-323 |
| R8.38 (0) | 396_R8.38__lp2-landing.md | — (none) |
| HUMAN-H28 (1) | 397_HUMAN-H28__dx1-reconcile.md | REQ-LH-015 |
| CAP8.1 (6) | 398_CAP8.1__gap-analysis.md | REQ-LH-008, REQ-LH-009, REQ-LH-025, REQ-LH-028, REQ-LH-033, REQ-LH-048 |
| CAP8.2 (2) | 399_CAP8.2__closure.md | REQ-LH-014, REQ-LH-037 |
| GATE-G48 (1) | 400_GATE-G48__accept.md | REQ-LH-018 |
| DOC8.1 (0) | 401_DOC8.1__docs.md | — (none) |

## Build contributors (Phase-4 fold-back)

Rows that build machinery or a recorded part an owner's acceptance relies on (JSON `build_contributors`; the JSON `contributors` list is the `verify_at` rows plus these). They never own the id and never become dispatch dependencies; the primary owner of every id is unchanged — Appendix A verbatim, no ownership deviation. 13 ids, 15 contributor legs; basis = the [split review](2026-11-30_round8-split-review.md) finding.

| id | primary (unchanged) | build contributor(s) | basis |
|---|---|---|---|
| REQ-LA-225 | GATE-G46 | R8.1 | §2 item 4 |
| REQ-LB-305 | R8.2 | R8.16, R8.21 | SR-03 |
| REQ-LB-306 | R8.16 | R8.2 | SR-03 |
| REQ-LB-318 | GATE-G43 | R8.9 | §2 item 4 |
| REQ-LB-323 | GATE-G47 | R8.9 | §2 item 4 |
| REQ-LB-338 | R8.17 | R8.8 | SR-04 |
| REQ-LB-341 | R8.16 | R8.2 | SR-03 |
| REQ-LE-107 | R8.29 | R8.28 | SR-05 |
| REQ-LE-144 | HUMAN-H25 | R8.33 | SR-18 |
| REQ-LH-008 | CAP8.1 | R8.1 | SR-07 |
| REQ-LH-009 | CAP8.1 | R8.8 | SR-07 |
| REQ-LH-015 | HUMAN-H28 | CAP8.2 | SR-20 |
| REQ-LH-035 | GATE-G42 | R8.21, R8.35 | SR-02; §2 item 4 |

## Register (one row per id)

| id | § | disposition | primary | AC hook | kind · layer | verify_at |
|---|---|---|---|---|---|---|
| REQ-LA-001 | §2.1 | adopted | R8.12 | `AC-2.1-1` | det · E | — |
| REQ-LA-002 | §2.1 | merged-with(REQ-LB-303) | R8.17 | `AC-2.1-2` | det · E | — |
| REQ-LA-003 | §2.1 | merged-with(REQ-LB-105) | R8.14 | `AC-2.1-3` | det · E | — |
| REQ-LA-004 | §2.1 | adopted (alias of REQ-LB-137) | R8.10 | `AC-2.1-4` | det · E | — |
| REQ-LA-005 | §2.1 | merged-with(REQ-LB-106) | R8.14 | `AC-2.1-5` | det · E | — |
| REQ-LA-006 | §2.1 | merged-with(REQ-LB-007) | R8.8 | `AC-2.1-6` | det · E | — |
| REQ-LA-007 | §2.1 | adopted | R8.10 | `AC-2.1-7` | det · E | — |
| REQ-LA-008 | §2.1 | adopted | R8.10 | `AC-2.1-8` | det · E | — |
| REQ-LA-009 | §2.1 | adopted | R8.10 | `AC-2.1-9` | det · E | — |
| REQ-LA-010 | §2.1 | merged-with(REQ-LB-310) | R8.2 | `AC-2.1-10` | det · E | — |
| REQ-LA-011 | §2.1 | merged-with(REQ-LB-314) | R8.2 | `AC-2.1-11` | det · E | — |
| REQ-LA-012 | §2.1 | merged-with(REQ-LB-131) | R8.10 | `AC-2.1-12` | det · E | — |
| REQ-LA-013 | §2.1 | merged-with(REQ-LB-134) | R8.12 | `AC-2.1-13` | det · E | — |
| REQ-LA-014 | §2.1 | adopted | R8.10 | `AC-2.1-14` | det · E | — |
| REQ-LA-015 | §2.1 | adopted | R8.10 | `AC-2.1-15` | det · E | — |
| REQ-LA-016 | §2.1 | adopted | R8.11 | `AC-2.1-16` | det · E | — |
| REQ-LA-017 | §2.1 | adopted (alias of REQ-LB-104); goldens superseded-by(REQ-LB-104) (C-08, Q-L9) | R8.10 | `AC-2.1-17` | det+agt · E | — |
| REQ-LA-018 | §2.1 | merged-with(REQ-LE-116) | R8.12 | `AC-2.1-18` | det · E | — |
| REQ-LA-101 | §2.2 | adopted | R8.16 | `AC-2.2-1` | det · E | — |
| REQ-LA-102 | §2.2 | adopted | R8.16 | `AC-2.2-2` | det · E | — |
| REQ-LA-103 | §2.2 | adopted | R8.16 | `AC-2.2-3` | det+agt · E | — |
| REQ-LA-104 | §2.2 | adopted | R8.16 | `AC-2.2-4` | det · E | — |
| REQ-LA-105 | §2.2 | adopted | R8.16 | `AC-2.2-5` | det · E | — |
| REQ-LA-106 | §2.2 | adopted (alias of REQ-LB-223) | R8.16 | `AC-2.2-6` | det · E | — |
| REQ-LA-107 | §2.2 | adopted | R8.16 | `AC-2.2-7` | det · E | — |
| REQ-LA-108 | §2.2 | adopted | R8.16 | `AC-2.2-8` | det · E | — |
| REQ-LA-109 | §2.2 | adopted | R8.16 | `AC-2.2-9` | det · E | — |
| REQ-LA-110 | §2.2 | adopted (alias of REQ-LB-131) | R8.17 | `AC-2.2-10` | det · E | — |
| REQ-LA-111 | §2.2 | adopted | R8.16 | `AC-2.2-11` | det · E | — |
| REQ-LA-112 | §2.2 | adopted | R8.17 | `AC-2.2-12` | det · E | — |
| REQ-LA-113 | §2.2 | adopted | R8.10 | `AC-2.2-13` | det · E | — |
| REQ-LA-114 | §2.2 | merged-with(REQ-LE-013) | R8.16 | `AC-2.2-14` | det+agt · E | — |
| REQ-LA-115 | §2.2 | merged-with(REQ-LB-325) | R8.16 | `AC-2.2-15` | det · E | — |
| REQ-LA-116 | §2.2 | adopted | R8.16 | `AC-2.2-16` | det+agt · E | — |
| REQ-LA-201 | §2.3 | adopted | R8.16 | `AC-2.3-1` | det · E | — |
| REQ-LA-202 | §2.3 | adopted | R8.16 | `AC-2.3-2` | det · E | — |
| REQ-LA-203 | §2.3 | adopted | R8.16 | `AC-2.3-3` | det · E | — |
| REQ-LA-204 | §2.3 | adopted | R8.16 | `AC-2.3-4` | det · E | — |
| REQ-LA-205 | §2.3 | adopted | R8.16 | `AC-2.3-5` | det · E | — |
| REQ-LA-206 | §2.3 | adopted | R8.16 | `AC-2.3-6` | det · E | — |
| REQ-LA-207 | §2.3 | merged-with(REQ-LB-339) | R8.16 | `AC-2.3-7` | det · E | — |
| REQ-LA-208 | §2.3 | adopted | R8.16 | `AC-2.3-8` | det · E | — |
| REQ-LA-209 | §2.3 | adopted | R8.16 | `AC-2.3-9` | det · E | — |
| REQ-LA-210 | §2.3 | adopted | R8.16 | `AC-2.3-10` | det · E | — |
| REQ-LA-211 | §2.3 | adopted | R8.16 | `AC-2.3-11` | det · E | — |
| REQ-LA-212 | §2.3 | adopted | R8.16 | `AC-2.3-12` | det · E | — |
| REQ-LA-213 | §2.3 | adopted | R8.16 | `AC-2.3-13` | det · E | — |
| REQ-LA-214 | §2.3 | adopted | R8.16 | `AC-2.3-14` | det · E | — |
| REQ-LA-215 | §2.3 | adopted | R8.16 | `AC-2.3-15` | det · E | — |
| REQ-LA-216 | §2.4 | adopted | R8.35 | `AC-2.4-1` | det · E | R8.36 · det · R |
| REQ-LA-217 | §2.4 | adopted | R8.35 | `AC-2.4-2` | det · E | — |
| REQ-LA-218 | §2.4 | adopted | R8.34 | `AC-2.4-3` | det · E | — |
| REQ-LA-219 | §2.4 | adopted | R8.34 | `AC-2.4-4` | det · E | R8.36 · det · R |
| REQ-LA-220 | §2.4 | adopted | R8.35 | `AC-2.4-5` | det · E | R8.37 · det · R |
| REQ-LA-221 | §2.4 | adopted | R8.35 | `AC-2.4-6` | det · E | R8.37 · det · R |
| REQ-LA-222 | §2.4 | adopted | R8.34 | `AC-2.4-7` | det · E | R8.36 · det · R |
| REQ-LA-223 | §2.4 | adopted | R8.34 | `AC-2.4-8` | det · E | R8.36 · det · R |
| REQ-LA-224 | §2.4 | adopted | R8.35 | `AC-2.4-9` | det · E | — |
| REQ-LA-225 | §2.4 | adopted | GATE-G46 | `AC-2.4-10` | det · E | — |
| REQ-LA-226 | §2.4 | adopted | R8.10 | `AC-2.4-11` | det · E | — |
| REQ-LA-227 | §2.4 | adopted | R8.37 | `AC-2.4-12` | det · E | R8.38 · det · P |
| REQ-LA-228 | §2.4 | adopted | R8.34 | `AC-2.4-13` | det · E | R8.36 · det · R |
| REQ-LA-229 | §2.4 | adopted (alias of REQ-LB-308) | R8.37 | `AC-2.4-14` | det · R | — |
| REQ-LA-230 | §2.4 | merged-with(REQ-LB-322) | R8.17 | `AC-2.4-15` | det · E | — |
| REQ-LB-001 | §3.1 | adopted | R8.8 | `AC-3.1-1` | det · E | — |
| REQ-LB-002 | §3.1 | adopted | R8.8 | `AC-3.1-2` | det · E | — |
| REQ-LB-003 | §3.1 | adopted (alias of REQ-LB-204) | R8.8 | `AC-3.1-3` | det · E | — |
| REQ-LB-004 | §3.1 | adopted | R8.8 | `AC-3.1-4` | det · E | — |
| REQ-LB-005 | §3.1 | adopted | R8.8 | `AC-3.1-5` | det · E | — |
| REQ-LB-006 | §3.1 | adopted | R8.8 | `AC-3.1-6` | det · E | — |
| REQ-LB-007 | §3.1 | adopted | R8.8 | `AC-3.1-7` | det · E | — |
| REQ-LB-008 | §3.1 | adopted | R8.8 | `AC-3.1-8` | det · E | — |
| REQ-LB-009 | §3.1 | merged-with(REQ-LB-115) | R8.11 | `AC-3.1-9` | det · E | — |
| REQ-LB-010 | §3.1 | adopted | R8.8 | `AC-3.1-10` | det · E | — |
| REQ-LB-011 | §3.1 | adopted | R8.8 | `AC-3.1-11` | det · E | — |
| REQ-LB-012 | §3.1 | merged-with(REQ-LB-232) | R8.17 | `AC-3.1-12` | det · E | — |
| REQ-LB-013 | §3.1 | merged-with(REQ-LB-210) | R8.13 | `AC-3.1-13` | det+agt · E | — |
| REQ-LB-014 | §3.1 | merged-with(REQ-LB-243) | R8.15 | `AC-3.1-14` | det · E | — |
| REQ-LB-015 | §3.1 | adopted | R8.15 | `AC-3.1-15` | det · E | — |
| REQ-LB-016 | §3.1 | merged-with(REQ-LB-332) | R8.21 | `AC-3.1-16` | det · E | R8.22 · det · P |
| REQ-LB-017 | §3.1 | adopted | R8.8 | `AC-3.1-17` | det · E | — |
| REQ-LB-018 | §3.1 | adopted (alias of REQ-LB-138) | R8.8 | `AC-3.1-18` | det · E | — |
| REQ-LB-019 | §3.1 | adopted (alias of REQ-LB-122) | R8.8 | `AC-3.1-19` | det · E | — |
| REQ-LB-020 | §3.1 | adopted | R8.8 | `AC-3.1-20` | det · E | — |
| REQ-LB-021 | §3.1 | merged-with(REQ-LB-337) | R8.9 | `AC-3.1-21` | det · E | — |
| REQ-LB-022 | §3.1 | adopted | R8.8 | `AC-3.1-22` | det+agt · E | — |
| REQ-LB-023 | §3.1 | adopted | R8.10 | `AC-3.1-23` | det · E | — |
| REQ-LB-024 | §3.1 | merged-with(REQ-LB-107) | R8.10 | `AC-3.1-24` | det · E | — |
| REQ-LB-025 | §3.1 | adopted | R8.15 | `AC-3.1-25` | det · E | — |
| REQ-LB-026 | §3.1 | adopted | R8.8 | `AC-3.1-26` | det · E | — |
| REQ-LB-101 | §3.2 | adopted | R8.10 | `AC-3.2-1` | det · E | — |
| REQ-LB-102 | §3.2 | adopted | R8.10 | `AC-3.2-2` | det · E | — |
| REQ-LB-103 | §3.2 | adopted | R8.10 | `AC-3.2-3` | det · E | — |
| REQ-LB-104 | §3.2 | adopted | R8.10 | `AC-3.2-4` | det · E | — |
| REQ-LB-105 | §3.2 | adopted | R8.10 | `AC-3.2-5` | det · E | — |
| REQ-LB-106 | §3.2 | adopted | R8.10 | `AC-3.2-6` | det · E | — |
| REQ-LB-107 | §3.2 | adopted | R8.10 | `AC-3.2-7` | det · E | — |
| REQ-LB-108 | §3.2 | adopted | R8.10 | `AC-3.2-8` | det+agt · E | — |
| REQ-LB-109 | §3.2 | adopted | R8.10 | `AC-3.2-9` | det · E | — |
| REQ-LB-110 | §3.2 | adopted (alias of REQ-LC-240) | R8.10 | `AC-3.2-10` | det · E | — |
| REQ-LB-111 | §3.2 | adopted | R8.10 | `AC-3.2-11` | det · E | — |
| REQ-LB-112 | §3.2 | adopted | R8.10 | `AC-3.2-12` | det · E | — |
| REQ-LB-113 | §3.2 | adopted | R8.10 | `AC-3.2-13` | det · E | — |
| REQ-LB-114 | §3.2 | adopted | R8.10 | `AC-3.2-14` | det · E | — |
| REQ-LB-115 | §3.2 | adopted | R8.11 | `AC-3.2-15` | det · E | — |
| REQ-LB-116 | §3.2 | adopted | R8.11 | `AC-3.2-16` | det · E | — |
| REQ-LB-117 | §3.2 | adopted | R8.11 | `AC-3.2-17` | det · E | — |
| REQ-LB-118 | §3.2 | adopted | R8.11 | `AC-3.2-18` | det · E | — |
| REQ-LB-119 | §3.2 | adopted | R8.11 | `AC-3.2-19` | det · E | — |
| REQ-LB-120 | §3.2 | adopted | R8.11 | `AC-3.2-20` | det · E | — |
| REQ-LB-121 | §3.2 | adopted | R8.11 | `AC-3.2-21` | det · E | — |
| REQ-LB-122 | §3.2 | adopted | R8.11 | `AC-3.2-22` | det · E | — |
| REQ-LB-123 | §3.2 | adopted | R8.11 | `AC-3.2-23` | det · E | — |
| REQ-LB-124 | §3.2 | adopted | R8.11 | `AC-3.2-24` | det · E | — |
| REQ-LB-125 | §3.2 | adopted | R8.11 | `AC-3.2-25` | det · E | — |
| REQ-LB-126 | §3.2 | adopted | R8.11 | `AC-3.2-26` | det · E | — |
| REQ-LB-127 | §3.2 | adopted (alias of REQ-LH-024) | R8.10 | `AC-3.2-27` | det · E | — |
| REQ-LB-128 | §3.2 | adopted | R8.11 | `AC-3.2-28` | det · E | — |
| REQ-LB-129 | §3.2 | adopted | R8.15 | `AC-3.2-29` | det · E | — |
| REQ-LB-130 | §3.2 | adopted | R8.10 | `AC-3.2-30` | det · E | — |
| REQ-LB-131 | §3.2 | adopted | R8.10 | `AC-3.2-31` | det · E | — |
| REQ-LB-132 | §3.2 | adopted | R8.10 | `AC-3.2-32` | det · E | — |
| REQ-LB-133 | §3.2 | adopted | R8.10 | `AC-3.2-33` | det+agt · E | — |
| REQ-LB-134 | §3.2 | adopted | R8.10 | `AC-3.2-34` | det · E | — |
| REQ-LB-135 | §3.2 | adopted | R8.10 | `AC-3.2-35` | det · E | — |
| REQ-LB-136 | §3.2 | adopted | R8.14 | `AC-3.2-36` | det+agt · E | — |
| REQ-LB-137 | §3.2 | adopted | R8.10 | `AC-3.2-37` | det · E | — |
| REQ-LB-138 | §3.2 | adopted | R8.11 | `AC-3.2-38` | det · E | — |
| REQ-LB-201 | §3.3 | adopted | R8.15 | `AC-3.3-1` | det · E | — |
| REQ-LB-202 | §3.3 | adopted | R8.15 | `AC-3.3-2` | det · E | — |
| REQ-LB-203 | §3.3 | adopted | R8.15 | `AC-3.3-3` | det · E | — |
| REQ-LB-204 | §3.3 | adopted | R8.14 | `AC-3.3-4` | det · E | — |
| REQ-LB-205 | §3.3 | adopted | R8.15 | `AC-3.3-5` | det · E | — |
| REQ-LB-206 | §3.3 | adopted | R8.15 | `AC-3.3-6` | det · E | — |
| REQ-LB-207 | §3.3 | adopted | R8.15 | `AC-3.3-7` | det · E | — |
| REQ-LB-208 | §3.3 | adopted | R8.15 | `AC-3.3-8` | det · E | — |
| REQ-LB-209 | §3.3 | adopted | R8.15 | `AC-3.3-9` | det · E | — |
| REQ-LB-210 | §3.3 | adopted | R8.13 | `AC-3.3-10` | det+agt · E | — |
| REQ-LB-211 | §3.3 | adopted | R8.13 | `AC-3.3-11` | det · E | — |
| REQ-LB-212 | §3.3 | adopted | R8.13 | `AC-3.3-12` | det · E | — |
| REQ-LB-213 | §3.3 | adopted | R8.13 | `AC-3.3-13` | det+agt · E | — |
| REQ-LB-214 | §3.3 | adopted | R8.13 | `AC-3.3-14` | det · E | — |
| REQ-LB-215 | §3.3 | adopted | R8.13 | `AC-3.3-15` | det · E | — |
| REQ-LB-216 | §3.3 | adopted | R8.13 | `AC-3.3-16` | det · E | — |
| REQ-LB-217 | §3.3 | adopted | R8.17 | `AC-3.3-17` | det · E | — |
| REQ-LB-218 | §3.3 | adopted (alias of REQ-LB-105) | R8.13 | `AC-3.3-18` | det · E | — |
| REQ-LB-219 | §3.3 | adopted | R8.13 | `AC-3.3-19` | det · E | — |
| REQ-LB-220 | §3.3 | adopted | R8.13 | `AC-3.3-20` | det · E | — |
| REQ-LB-221 | §3.3 | adopted | R8.13 | `AC-3.3-21` | det · E | — |
| REQ-LB-222 | §3.3 | adopted | R8.13 | `AC-3.3-22` | det · E | — |
| REQ-LB-223 | §3.3 | adopted | R8.14 | `AC-3.3-23` | det · E | — |
| REQ-LB-224 | §3.3 | adopted | R8.14 | `AC-3.3-24` | det · E | — |
| REQ-LB-225 | §3.3 | merged-with(REQ-LB-303) | R8.17 | `AC-3.3-25` | det · E | — |
| REQ-LB-226 | §3.3 | adopted | R8.17 | `AC-3.3-26` | det · E | — |
| REQ-LB-227 | §3.3 | adopted | R8.14 | `AC-3.3-27` | det · E | — |
| REQ-LB-228 | §3.3 | adopted | R8.14 | `AC-3.3-28` | det · E | — |
| REQ-LB-229 | §3.3 | adopted | R8.14 | `AC-3.3-29` | det+agt · E | — |
| REQ-LB-230 | §3.3 | adopted | R8.14 | `AC-3.3-30` | det · E | — |
| REQ-LB-231 | §3.3 | adopted | R8.17 | `AC-3.3-31` | det · E | — |
| REQ-LB-232 | §3.3 | adopted | R8.17 | `AC-3.3-32` | det+agt · E | — |
| REQ-LB-233 | §3.3 | adopted | R8.17 | `AC-3.3-33` | det · E | — |
| REQ-LB-234 | §3.3 | adopted | R8.14 | `AC-3.3-34` | det · E | — |
| REQ-LB-235 | §3.3 | adopted | R8.17 | `AC-3.3-35` | det · E | — |
| REQ-LB-236 | §3.3 | adopted | R8.14 | `AC-3.3-36` | det · E | — |
| REQ-LB-237 | §3.3 | adopted | R8.17 | `AC-3.3-37` | det+agt · E | — |
| REQ-LB-238 | §3.3 | adopted | R8.15 | `AC-3.3-38` | det · E | — |
| REQ-LB-239 | §3.3 | adopted | R8.13 | `AC-3.3-39` | det · E | — |
| REQ-LB-240 | §3.3 | adopted | R8.13 | `AC-3.3-40` | det+agt · D | — |
| REQ-LB-241 | §3.3 | adopted | R8.13 | `AC-3.3-41` | det · E | — |
| REQ-LB-242 | §3.3 | adopted | GATE-G41 | `AC-3.3-42` | agt · D | — |
| REQ-LB-243 | §3.3 | adopted | R8.15 | `AC-3.3-43` | det · E | — |
| REQ-LB-244 | §3.3 | adopted | R8.15 | `AC-3.3-44` | det · E | — |
| REQ-LB-245 | §3.3 | adopted | R8.15 | `AC-3.3-45` | det · E | — |
| REQ-LB-246 | §3.3 | adopted | R8.18 | `AC-3.3-46` | det · E | — |
| REQ-LB-247 | §3.3 | adopted | R8.18 | `AC-3.3-47` | det+agt · D | — |
| REQ-LB-248 | §3.3 | adopted | R8.15 | `AC-3.3-48` | det · E | — |
| REQ-LB-249 | §3.3 | adopted | R8.17 | `AC-3.3-49` | det · E | — |
| REQ-LB-250 | §3.3 | adopted | R8.17 | `AC-3.3-50` | det · E | — |
| REQ-LB-251 | §3.3 | adopted | R8.17 | `AC-3.3-51` | det · E | — |
| REQ-LB-301 | §3.4 | adopted | R8.23 | `AC-3.4-1` | det · E | — |
| REQ-LB-302 | §3.4 | adopted | R8.23 | `AC-3.4-2` | det · E | — |
| REQ-LB-303 | §3.4 | adopted | R8.17 | `AC-3.4-3` | det · E | — |
| REQ-LB-304 | §3.4 | adopted | R8.17 | `AC-3.4-4` | det · E | — |
| REQ-LB-305 | §3.4 | adopted | R8.2 | `AC-3.4-5` | det · E | — |
| REQ-LB-306 | §3.4 | adopted | R8.16 | `AC-3.4-6` | det · E | — |
| REQ-LB-307 | §3.4 | adopted | R8.16 | `AC-3.4-7` | det · E | — |
| REQ-LB-308 | §3.4 | adopted | R8.35 | `AC-3.4-8` | det · E | — |
| REQ-LB-309 | §3.4 | adopted | R8.35 | `AC-3.4-9` | det+agt · E | — |
| REQ-LB-310 | §3.4 | adopted | R8.2 | `AC-3.4-10` | det+agt · E | — |
| REQ-LB-311 | §3.4 | adopted | R8.9 | `AC-3.4-11` | det · E | — |
| REQ-LB-312 | §3.4 | adopted (alias of REQ-LB-002) | R8.9 | `AC-3.4-12` | det · E | — |
| REQ-LB-313 | §3.4 | adopted | R8.9 | `AC-3.4-13` | det · E | — |
| REQ-LB-314 | §3.4 | adopted | R8.9 | `AC-3.4-14` | det · E | — |
| REQ-LB-315 | §3.4 | adopted | R8.9 | `AC-3.4-15` | det · E | — |
| REQ-LB-316 | §3.4 | adopted | R8.9 | `AC-3.4-16` | det · E | — |
| REQ-LB-317 | §3.4 | adopted | R8.9 | `AC-3.4-17` | det · E | — |
| REQ-LB-318 | §3.4 | adopted | GATE-G43 | `AC-3.4-18` | det+agt · E | — |
| REQ-LB-319 | §3.4 | adopted | R8.23 | `AC-3.4-19` | det+agt · E | — |
| REQ-LB-320 | §3.4 | adopted | R8.9 | `AC-3.4-20` | det · E | — |
| REQ-LB-321 | §3.4 | adopted | R8.22 | `AC-3.4-21` | det+agt · E | — |
| REQ-LB-322 | §3.4 | adopted | R8.17 | `AC-3.4-22` | det · E | — |
| REQ-LB-323 | §3.4 | adopted | GATE-G47 | `AC-3.4-23` | det+agt · E | — |
| REQ-LB-324 | §3.4 | adopted | R8.23 | `AC-3.4-24` | det · E | — |
| REQ-LB-325 | §3.4 | adopted | R8.16 | `AC-3.4-25` | det+agt · E | — |
| REQ-LB-326 | §3.4 | adopted | R8.2 | `AC-3.4-26` | det · E | — |
| REQ-LB-327 | §3.4 | adopted | R8.22 | `AC-3.4-27` | det · E | — |
| REQ-LB-328 | §3.4 | adopted | R8.2 | `AC-3.4-28` | det · E | — |
| REQ-LB-329 | §3.4 | adopted | R8.9 | `AC-3.4-29` | det · E | — |
| REQ-LB-330 | §3.4 | adopted | R8.9 | `AC-3.4-30` | det · E | — |
| REQ-LB-331 | §3.4 | adopted | R8.21 | `AC-3.4-31` | det · E | — |
| REQ-LB-332 | §3.4 | adopted | R8.21 | `AC-3.4-32` | det · E | R8.22 · det · P |
| REQ-LB-333 | §3.4 | adopted | R8.21 | `AC-3.4-33` | agt · D | R8.22 · det · P; R8.36 · det · P |
| REQ-LB-334 | §3.4 | adopted | R8.21 | `AC-3.4-34` | det+agt · E | — |
| REQ-LB-335 | §3.4 | adopted | R8.21 | `AC-3.4-35` | det · E | — |
| REQ-LB-336 | §3.4 | adopted | R8.9 | `AC-3.4-36` | det · E | R8.27 · det · P; CAP8.2 · det · P |
| REQ-LB-337 | §3.4 | adopted | R8.9 | `AC-3.4-37` | det · E | — |
| REQ-LB-338 | §3.4 | adopted | R8.17 | `AC-3.4-38` | det+agt · E | — |
| REQ-LB-339 | §3.4 | adopted | R8.17 | `AC-3.4-39` | det · E | — |
| REQ-LB-340 | §3.4 | adopted | R8.9 | `AC-3.4-40` | det · E | — |
| REQ-LB-341 | §3.4 | adopted | R8.16 | `AC-3.4-41` | det · E | — |
| REQ-LB-342 | §3.4 | adopted | R8.16 | `AC-3.4-42` | det · E | — |
| REQ-LB-343 | §3.4 | adopted | R8.22 | `AC-3.4-43` | det+agt · E | — |
| REQ-LC-001 | §4.1 | merged-with(REQ-LC-201) | R8.24 | `AC-4.1-1` | det · E | — |
| REQ-LC-002 | §4.1 | adopted (alias of REQ-LC-204) | R8.24 | `AC-4.1-2` | det+agt · E | — |
| REQ-LC-003 | §4.1 | merged-with(REQ-LC-205) | R8.24 | `AC-4.1-3` | det · E | — |
| REQ-LC-004 | §4.1 | merged-with(REQ-LC-206) | R8.19 | `AC-4.1-4` | det · E | — |
| REQ-LC-005 | §4.1 | merged-with(REQ-LC-116) | R8.7 | `AC-4.1-5` | det · E | — |
| REQ-LC-006 | §4.1 | merged-with(REQ-LC-117) | R8.7 | `AC-4.1-6` | det · E | — |
| REQ-LC-007 | §4.1 | merged-with(REQ-LC-102) | R8.7 | `AC-4.1-7` | det · E | — |
| REQ-LC-008 | §4.1 | merged-with(REQ-LC-105) | R8.6 | `AC-4.1-8` | det · E | — |
| REQ-LC-009 | §4.1 | merged-with(REQ-LC-109) | R8.7 | `AC-4.1-9` | det · E | — |
| REQ-LC-010 | §4.1 | merged-with(REQ-LC-121) | R8.6 | `AC-4.1-10` | det+agt · E | — |
| REQ-LC-011 | §4.1 | merged-with(REQ-LC-111) | R8.7 | `AC-4.1-11` | det · E | — |
| REQ-LC-012 | §4.1 | merged-with(REQ-LC-114) | R8.7 | `AC-4.1-12` | det · E | — |
| REQ-LC-013 | §4.1 | merged-with(REQ-LC-118) | R8.7 | `AC-4.1-13` | det · E | — |
| REQ-LC-014 | §4.1 | adopted | R8.7 | `AC-4.1-14` | det · E | — |
| REQ-LC-015 | §4.1 | merged-with(REQ-LC-216) | R8.19 | `AC-4.1-15` | det · E | — |
| REQ-LC-016 | §4.1 | merged-with(REQ-LC-255) | R8.19 | `AC-4.1-16` | det+agt · E | — |
| REQ-LC-017 | §4.1 | merged-with(REQ-LC-243) | R8.19 | `AC-4.1-17` | det · E | — |
| REQ-LC-018 | §4.1 | adopted | R8.19 | `AC-4.1-18` | det · E | — |
| REQ-LC-019 | §4.1 | merged-with(REQ-LC-256) | R8.19 | `AC-4.1-19` | det · E | — |
| REQ-LC-020 | §4.1 | adopted | R8.19 | `AC-4.1-20` | det · E | — |
| REQ-LC-021 | §4.1 | adopted | R8.19 | `AC-4.1-21` | det · E | — |
| REQ-LC-022 | §4.1 | merged-with(REQ-LC-240) | R8.19 | `AC-4.1-22` | det · E | — |
| REQ-LC-023 | §4.1 | merged-with(REQ-LC-232) | R8.7 | `AC-4.1-23` | det+agt · E | — |
| REQ-LC-024 | §4.1 | merged-with(REQ-LC-254) | R8.27 | `AC-4.1-24` | det · P | — |
| REQ-LC-025 | §4.1 | adopted | R8.19 | `AC-4.1-25` | det · E | — |
| REQ-LC-026 | §4.1 | merged-with(REQ-LC-234) | R8.20 | `AC-4.1-26` | det+agt · E | — |
| REQ-LC-027 | §4.1 | adopted | R8.1 | `AC-4.1-27` | det · E | — |
| REQ-LC-028 | §4.1 | merged-with(REQ-LH-002) | R8.1 | `AC-4.1-28` | det · E | R8.2 · det · E |
| REQ-LC-101 | §4.2 | adopted | R8.7 | `AC-4.2-1` | det · E | — |
| REQ-LC-102 | §4.2 | adopted | R8.7 | `AC-4.2-2` | det · E | — |
| REQ-LC-103 | §4.2 | adopted | R8.7 | `AC-4.2-3` | det · E | — |
| REQ-LC-104 | §4.2 | adopted | R8.6 | `AC-4.2-4` | det · E | — |
| REQ-LC-105 | §4.2 | adopted | R8.6 | `AC-4.2-5` | det · E | — |
| REQ-LC-106 | §4.2 | adopted | R8.6 | `AC-4.2-6` | det · E | — |
| REQ-LC-107 | §4.2 | adopted | R8.6 | `AC-4.2-7` | det · E | — |
| REQ-LC-108 | §4.2 | adopted | R8.6 | `AC-4.2-8` | det · E | — |
| REQ-LC-109 | §4.2 | adopted | R8.7 | `AC-4.2-9` | det · E | — |
| REQ-LC-110 | §4.2 | adopted | R8.7 | `AC-4.2-10` | det · E | — |
| REQ-LC-111 | §4.2 | adopted | R8.7 | `AC-4.2-11` | det+agt · E | R8.27 · det+agt · P |
| REQ-LC-112 | §4.2 | adopted | R8.7 | `AC-4.2-12` | det+agt · E | — |
| REQ-LC-113 | §4.2 | adopted | R8.6 | `AC-4.2-13` | det · E | — |
| REQ-LC-114 | §4.2 | adopted | R8.7 | `AC-4.2-14` | det · E | — |
| REQ-LC-115 | §4.2 | adopted | R8.7 | `AC-4.2-15` | det+agt · E | — |
| REQ-LC-116 | §4.2 | adopted | R8.7 | `AC-4.2-16` | det · E | — |
| REQ-LC-117 | §4.2 | adopted | R8.7 | `AC-4.2-17` | det · E | — |
| REQ-LC-118 | §4.2 | adopted | R8.7 | `AC-4.2-18` | det · E | — |
| REQ-LC-119 | §4.2 | adopted | R8.30 | `AC-4.2-19` | det · E | — |
| REQ-LC-120 | §4.2 | adopted | GATE-G40 | `AC-4.2-20` | det · E | — |
| REQ-LC-121 | §4.2 | adopted | R8.7 | `AC-4.2-21` | det+agt · E | — |
| REQ-LC-122 | §4.2 | adopted | R8.7 | `AC-4.2-22` | det · E | — |
| REQ-LC-123 | §4.2 | adopted | R8.6 | `AC-4.2-23` | det · E | — |
| REQ-LC-124 | §4.2 | adopted | R8.7 | `AC-4.2-24` | det+agt · E | — |
| REQ-LC-125 | §4.2 | adopted | R8.7 | `AC-4.2-25` | det · E | — |
| REQ-LC-201 | §4.3 | adopted | R8.24 | `AC-4.3-1` | det+agt · E | R8.27 · det · E |
| REQ-LC-202 | §4.3 | adopted | R8.24 | `AC-4.3-2` | det · E | — |
| REQ-LC-203 | §4.3 | adopted | R8.19 | `AC-4.3-3` | det · E | — |
| REQ-LC-204 | §4.3 | adopted | R8.19 | `AC-4.3-4` | det · E | — |
| REQ-LC-205 | §4.3 | adopted | R8.24 | `AC-4.3-5` | det · E | — |
| REQ-LC-206 | §4.3 | adopted | R8.24 | `AC-4.3-6` | det · E | R8.29 · det · E |
| REQ-LC-207 | §4.3 | adopted | R8.27 | `AC-4.3-7` | det · P | — |
| REQ-LC-208 | §4.3 | adopted | R8.24 | `AC-4.3-8` | det · E | — |
| REQ-LC-209 | §4.3 | merged-with(REQ-LE-118) | R8.19 | `AC-4.3-9` | det · E | — |
| REQ-LC-210 | §4.3 | adopted | R8.24 | `AC-4.3-10` | det+agt · E | — |
| REQ-LC-211 | §4.3 | adopted | R8.24 | `AC-4.3-11` | det+agt · E | — |
| REQ-LC-212 | §4.3 | adopted | R8.24 | `AC-4.3-12` | det+agt · E | R8.27 · det · E |
| REQ-LC-213 | §4.3 | adopted | R8.20 | `AC-4.3-13` | det+agt · E | — |
| REQ-LC-214 | §4.3 | merged-with(REQ-LC-201) | R8.24 | `AC-4.3-14` | det · E | — |
| REQ-LC-215 | §4.3 | adopted | R8.24 | `AC-4.3-15` | det · E | — |
| REQ-LC-216 | §4.3 | adopted | R8.19 | `AC-4.3-16` | det+agt · D | — |
| REQ-LC-217 | §4.3 | adopted | R8.19 | `AC-4.3-17` | det · E | — |
| REQ-LC-218 | §4.3 | adopted | R8.19 | `AC-4.3-18` | det · E | — |
| REQ-LC-219 | §4.3 | adopted | R8.19 | `AC-4.3-19` | agt · D | — |
| REQ-LC-220 | §4.3 | adopted | R8.20 | `AC-4.3-20` | det · E | — |
| REQ-LC-221 | §4.3 | adopted | R8.20 | `AC-4.3-21` | det+agt · E | — |
| REQ-LC-222 | §4.3 | adopted | R8.20 | `AC-4.3-22` | det · E | — |
| REQ-LC-223 | §4.3 | adopted | R8.20 | `AC-4.3-23` | det · E | — |
| REQ-LC-224 | §4.3 | adopted | R8.20 | `AC-4.3-24` | det+agt · D | — |
| REQ-LC-225 | §4.3 | adopted | R8.19 | `AC-4.3-25` | det · E | — |
| REQ-LC-226 | §4.3 | adopted | R8.28 | `AC-4.3-26` | det · E | — |
| REQ-LC-227 | §4.3 | adopted | R8.28 | `AC-4.3-27` | det · E | — |
| REQ-LC-228 | §4.3 | adopted | R8.20 | `AC-4.3-28` | det · E | — |
| REQ-LC-229 | §4.3 | merged-with(REQ-LE-110) | R8.24 | `AC-4.3-29` | det+agt · E | — |
| REQ-LC-230 | §4.3 | merged-with(REQ-LE-107) | R8.28 | `AC-4.3-30` | det · E | — |
| REQ-LC-231 | §4.3 | adopted | R8.19 | `AC-4.3-31` | agt · D | — |
| REQ-LC-232 | §4.3 | adopted | R8.31 | `AC-4.3-32` | det · E | — |
| REQ-LC-233 | §4.3 | adopted | R8.24 | `AC-4.3-33` | det · E | — |
| REQ-LC-234 | §4.3 | adopted | R8.20 | `AC-4.3-34` | det · E | — |
| REQ-LC-235 | §4.3 | adopted | R8.20 | `AC-4.3-35` | det · E | — |
| REQ-LC-236 | §4.3 | adopted | R8.20 | `AC-4.3-36` | det · E | — |
| REQ-LC-237 | §4.3 | adopted | R8.19 | `AC-4.3-37` | det+agt · E | — |
| REQ-LC-238 | §4.3 | adopted | R8.20 | `AC-4.3-38` | det · E | — |
| REQ-LC-239 | §4.3 | adopted | R8.19 | `AC-4.3-39` | det+agt · E | — |
| REQ-LC-240 | §4.3 | adopted | R8.19 | `AC-4.3-40` | det · E | — |
| REQ-LC-241 | §4.3 | adopted | R8.19 | `AC-4.3-41` | det · E | — |
| REQ-LC-242 | §4.3 | adopted | R8.19 | `AC-4.3-42` | det · E | — |
| REQ-LC-243 | §4.3 | adopted | R8.19 | `AC-4.3-43` | det · E | — |
| REQ-LC-244 | §4.3 | adopted | R8.19 | `AC-4.3-44` | det+agt · E | — |
| REQ-LC-245 | §4.3 | adopted | R8.19 | `AC-4.3-45` | det+agt · E | — |
| REQ-LC-246 | §4.3 | adopted | R8.19 | `AC-4.3-46` | det · E | — |
| REQ-LC-247 | §4.3 | adopted (alias of REQ-LD-134) | R8.25 | `AC-4.3-47` | det+agt · E | — |
| REQ-LC-248 | §4.3 | adopted | R8.25 | `AC-4.3-48` | det · E | — |
| REQ-LC-249 | §4.3 | merged-with(REQ-LE-125) | R8.32 | `AC-4.3-49` | det+agt · P | — |
| REQ-LC-250 | §4.3 | adopted | GATE-G45 | `AC-4.3-50` | agt · D | — |
| REQ-LC-251 | §4.3 | adopted | R8.31 | `AC-4.3-51` | det · E | — |
| REQ-LC-252 | §4.3 | adopted | R8.31 | `AC-4.3-52` | det · E | — |
| REQ-LC-253 | §4.3 | adopted | GATE-G40 | `AC-4.3-53` | det · E | — |
| REQ-LC-254 | §4.3 | adopted | R8.19 | `AC-4.3-54` | det · E | R8.27 · det · E; R8.29 · det · E |
| REQ-LC-255 | §4.3 | adopted | R8.19 | `AC-4.3-55` | agt · D | — |
| REQ-LC-256 | §4.3 | adopted | R8.19 | `AC-4.3-56` | det · E | — |
| REQ-LC-257 | §4.3 | adopted | R8.19 | `AC-4.3-57` | det · E | — |
| REQ-LC-258 | §4.3 | adopted | R8.19 | `AC-4.3-58` | det · E | — |
| REQ-LD-001 | §5.1 | merged-with(REQ-LD-101) | R8.4 | `AC-5.1-1` | det · E | — |
| REQ-LD-002 | §5.1 | merged-with(REQ-LD-102) | R8.4 | `AC-5.1-2` | det · E | — |
| REQ-LD-003 | §5.1 | merged-with(REQ-LD-101) | R8.4 | `AC-5.1-3` | det · E | — |
| REQ-LD-004 | §5.1 | merged-with(REQ-LD-107) | R8.4 | `AC-5.1-4` | det · E | — |
| REQ-LD-005 | §5.1 | merged-with(REQ-LD-108) | R8.4 | `AC-5.1-5` | det · E | — |
| REQ-LD-006 | §5.1 | merged-with(REQ-LD-109) | R8.4 | `AC-5.1-6` | det · E | — |
| REQ-LD-007 | §5.1 | merged-with(REQ-LD-113) | R8.4 | `AC-5.1-7` | det · E | — |
| REQ-LD-008 | §5.1 | merged-with(REQ-LD-112) | R8.4 | `AC-5.1-8` | det · E | — |
| REQ-LD-009 | §5.1 | merged-with(REQ-LD-110) | R8.4 | `AC-5.1-9` | det · E | — |
| REQ-LD-010 | §5.1 | adopted | R8.24 | `AC-5.1-10` | det · E | — |
| REQ-LD-011 | §5.1 | adopted (alias of REQ-LC-206); interim numerals superseded-by(REQ-LE-129) (C-26) — v0.1 merged-with (RV-11) | R8.29 | `AC-5.1-11` | det+agt · D | — |
| REQ-LD-020 | §5.1 | merged-with(REQ-LD-121) | R8.26 | `AC-5.1-12` | det · E | — |
| REQ-LD-021 | §5.1 | merged-with(REQ-LD-122) | R8.26 | `AC-5.1-13` | det · E | — |
| REQ-LD-022 | §5.1 | merged-with(REQ-LD-126) | R8.5 | `AC-5.1-14` | det · E | R8.26 · det · E |
| REQ-LD-023 | §5.1 | merged-with(REQ-LD-128) | R8.26 | `AC-5.1-15` | det · E | — |
| REQ-LD-024 | §5.1 | merged-with(REQ-LD-130) | R8.5 | `AC-5.1-16` | det · E | R8.27 · det · P |
| REQ-LD-025 | §5.1 | merged-with(REQ-LD-123) | R8.5 | `AC-5.1-17` | det · E | — |
| REQ-LD-026 | §5.1 | merged-with(REQ-LD-129) | R8.27 | `AC-5.1-18` | det · P | — |
| REQ-LD-027 | §5.1 | merged-with(REQ-LD-137) | R8.27 | `AC-5.1-19` | det · P | — |
| REQ-LD-028 | §5.1 | merged-with(REQ-LD-135) | R8.5 | `AC-5.1-20` | det · E | R8.27 · det · P |
| REQ-LD-029 | §5.1 | merged-with(REQ-LD-132) | R8.5 | `AC-5.1-21` | det · E | — |
| REQ-LD-030 | §5.1 | merged-with(REQ-LD-134) | R8.25 | `AC-5.1-22` | det+agt · E | — |
| REQ-LD-031 | §5.1 | merged-with(REQ-LD-133) | R8.25 | `AC-5.1-23` | det+agt · E | — |
| REQ-LD-032 | §5.1 | adopted | R8.27 | `AC-5.1-24` | det · P | — |
| REQ-LD-040 | §5.1 | merged-with(REQ-LD-125) | R8.5 | `AC-5.1-25` | det · E | R8.27 · det · P |
| REQ-LD-041 | §5.1 | merged-with(REQ-LD-124) | R8.5 | `AC-5.1-26` | det · E | — |
| REQ-LD-042 | §5.1 | merged-with(REQ-LD-151) | R8.27 | `AC-5.1-27` | det · P | — |
| REQ-LD-043 | §5.1 | merged-with(REQ-LD-153) | R8.27 | `AC-5.1-28` | det · P | — |
| REQ-LD-044 | §5.1 | merged-with(REQ-LD-155) | R8.25 | `AC-5.1-29` | agt · D | R8.27 · det · P |
| REQ-LD-045 | §5.1 | adopted | R8.25 | `AC-5.1-30` | det · E | — |
| REQ-LD-101 | §5.2 | adopted | R8.4 | `AC-5.2-1` | det · E | — |
| REQ-LD-102 | §5.2 | adopted | R8.4 | `AC-5.2-2` | det · E | — |
| REQ-LD-103 | §5.2 | adopted | R8.4 | `AC-5.2-3` | det · E | — |
| REQ-LD-104 | §5.2 | adopted | R8.4 | `AC-5.2-4` | det · E | — |
| REQ-LD-105 | §5.2 | adopted | R8.4 | `AC-5.2-5` | det · E | — |
| REQ-LD-106 | §5.2 | adopted | R8.4 | `AC-5.2-6` | det · E | — |
| REQ-LD-107 | §5.2 | adopted | R8.4 | `AC-5.2-7` | det · E | — |
| REQ-LD-108 | §5.2 | adopted | R8.4 | `AC-5.2-8` | det · E | — |
| REQ-LD-109 | §5.2 | adopted | R8.4 | `AC-5.2-9` | det · E | — |
| REQ-LD-110 | §5.2 | adopted | R8.4 | `AC-5.2-10` | det · E | — |
| REQ-LD-112 | §5.2 | adopted | R8.4 | `AC-5.2-11` | det · E | — |
| REQ-LD-113 | §5.2 | adopted | R8.4 | `AC-5.2-12` | det · E | — |
| REQ-LD-114 | §5.2 | adopted | R8.4 | `AC-5.2-13` | det · E | — |
| REQ-LD-115 | §5.2 | adopted | R8.4 | `AC-5.2-14` | det · E | — |
| REQ-LD-116 | §5.2 | adopted | R8.4 | `AC-5.2-15` | det · E | R8.27 · det · E |
| REQ-LD-120 | §5.2 | adopted | R8.5 | `AC-5.2-16` | det · E | — |
| REQ-LD-121 | §5.2 | adopted | R8.5 | `AC-5.2-17` | det · E | R8.26 · det · E |
| REQ-LD-122 | §5.2 | adopted | R8.26 | `AC-5.2-18` | det · E | — |
| REQ-LD-123 | §5.2 | adopted | R8.5 | `AC-5.2-19` | det · E | — |
| REQ-LD-124 | §5.2 | adopted | R8.5 | `AC-5.2-20` | det · E | R8.27 · det · P |
| REQ-LD-125 | §5.2 | adopted | R8.5 | `AC-5.2-21` | det · E | R8.27 · det · P |
| REQ-LD-126 | §5.2 | adopted | R8.5 | `AC-5.2-22` | det · E | R8.26 · det · E |
| REQ-LD-127 | §5.2 | adopted | R8.5 | `AC-5.2-23` | det · E | R8.27 · det · P |
| REQ-LD-128 | §5.2 | adopted | R8.26 | `AC-5.2-24` | det · E | — |
| REQ-LD-129 | §5.2 | adopted | R8.27 | `AC-5.2-25` | det · P | — |
| REQ-LD-130 | §5.2 | adopted | R8.5 | `AC-5.2-26` | det · E | — |
| REQ-LD-131 | §5.2 | adopted | R8.5 | `AC-5.2-27` | det+agt · E | R8.27 · det · P |
| REQ-LD-132 | §5.2 | adopted | R8.5 | `AC-5.2-28` | det · E | — |
| REQ-LD-133 | §5.2 | adopted | R8.27 | `AC-5.2-29` | agt · D | — |
| REQ-LD-134 | §5.2 | adopted | R8.25 | `AC-5.2-30` | det+agt · E | — |
| REQ-LD-135 | §5.2 | adopted | R8.5 | `AC-5.2-31` | det · E | R8.27 · det · P |
| REQ-LD-136 | §5.2 | adopted | R8.27 | `AC-5.2-32` | det · P | — |
| REQ-LD-137 | §5.2 | adopted | R8.27 | `AC-5.2-33` | det · P | — |
| REQ-LD-138 | §5.2 | adopted | R8.27 | `AC-5.2-34` | det+agt · P | — |
| REQ-LD-139 | §5.2 | adopted | R8.5 | `AC-5.2-35` | agt · D | — |
| REQ-LD-150 | §5.2 | adopted | R8.1 | `AC-5.2-36` | det+agt · E | — |
| REQ-LD-151 | §5.2 | adopted | R8.27 | `AC-5.2-37` | det · P | — |
| REQ-LD-152 | §5.2 | adopted | R8.27 | `AC-5.2-38` | det+agt · P | — |
| REQ-LD-153 | §5.2 | adopted | R8.27 | `AC-5.2-39` | det · P | — |
| REQ-LD-154 | §5.2 | adopted | R8.27 | `AC-5.2-40` | det · P | — |
| REQ-LD-155 | §5.2 | adopted | R8.25 | `AC-5.2-41` | agt · D | R8.27 · det · P |
| REQ-LD-156 | §5.2 | adopted | GATE-G40 | `AC-5.2-42` | agt · D | — |
| REQ-LD-157 | §5.2 | adopted | R8.27 | `AC-5.2-43` | det · P | — |
| REQ-LD-158 | §5.2 | adopted | R8.27 | `AC-5.2-44` | det · P | — |
| REQ-LD-170 | §5.2 | adopted | GATE-G40 | `AC-5.2-45` | agt · D | — |
| REQ-LE-001 | §6.1 | adopted | R8.2 | `AC-6.1-1` | det+agt · E | — |
| REQ-LE-002 | §6.1 | merged-with(REQ-LE-113) | R8.12 | `AC-6.1-2` | agt · D | — |
| REQ-LE-003 | §6.1 | adopted | R8.32 | `AC-6.1-3` | det · E | — |
| REQ-LE-004 | §6.1 | adopted | R8.3 | `AC-6.1-4` | det · E | — |
| REQ-LE-005 | §6.1 | merged-with(REQ-LB-331) | R8.21 | `AC-6.1-5` | det · E | — |
| REQ-LE-006 | §6.1 | adopted | R8.3 | `AC-6.1-6` | det · E | — |
| REQ-LE-007 | §6.1 | adopted | R8.21 | `AC-6.1-7` | det+agt · E | — |
| REQ-LE-008 | §6.1 | adopted (alias of REQ-LE-112) | R8.15 | `AC-6.1-8` | det · E | — |
| REQ-LE-009 | §6.1 | adopted | R8.21 | `AC-6.1-9` | det · E | — |
| REQ-LE-010 | §6.1 | adopted (alias of REQ-LC-211) | R8.15 | `AC-6.1-10` | det+agt · E | — |
| REQ-LE-011 | §6.1 | adopted | R8.3 | `AC-6.1-11` | det · E | — |
| REQ-LE-012 | §6.1 | merged-with(REQ-LB-332) | R8.21 | `AC-6.1-12` | det · E | R8.22 · det · P |
| REQ-LE-013 | §6.1 | adopted | R8.16 | `AC-6.1-13` | det · E | — |
| REQ-LE-014 | §6.1 | adopted (alias of REQ-LC-254) | R8.19 | `AC-6.1-14` | agt · D | R8.29 · det · E |
| REQ-LE-015 | §6.1 | adopted | R8.3 | `AC-6.1-15` | det+agt · E | — |
| REQ-LE-016 | §6.1 | adopted (alias of REQ-LD-152) — alias recorded at O2 (RV-11) | R8.25 | `AC-6.1-16` | det · E | R8.27 · det · P |
| REQ-LE-017 | §6.1 | adopted | R8.3 | `AC-6.1-17` | det+agt · D | — |
| REQ-LE-018 | §6.1 | adopted | R8.3 | `AC-6.1-18` | det · E | — |
| REQ-LE-101 | §6.2 | adopted | R8.29 | `AC-6.2-1` | det · E | — |
| REQ-LE-102 | §6.2 | adopted | R8.29 | `AC-6.2-2` | det+agt · E | — |
| REQ-LE-103 | §6.2 | adopted | R8.29 | `AC-6.2-3` | det · E | HUMAN-H24 · det+agt · P |
| REQ-LE-104 | §6.2 | adopted | R8.29 | `AC-6.2-4` | det · E | HUMAN-H24 · det+agt · P |
| REQ-LE-105 | §6.2 | adopted | R8.29 | `AC-6.2-5` | det · E | HUMAN-H24 · det · P |
| REQ-LE-106 | §6.2 | adopted | R8.29 | `AC-6.2-6` | det · E | — |
| REQ-LE-107 | §6.2 | adopted | R8.29 | `AC-6.2-7` | det · E | HUMAN-H25 · det · P |
| REQ-LE-108 | §6.2 | adopted | R8.29 | `AC-6.2-8` | det+agt · D | HUMAN-H24 · agt · P |
| REQ-LE-109 | §6.2 | adopted | HUMAN-H24 | `AC-6.2-9` | agt · P | — |
| REQ-LE-110 | §6.2 | adopted | R8.29 | `AC-6.2-10` | det+agt · E | — |
| REQ-LE-111 | §6.2 | adopted | R8.12 | `AC-6.2-11` | det · E | — |
| REQ-LE-112 | §6.2 | adopted | R8.12 | `AC-6.2-12` | det · E | — |
| REQ-LE-113 | §6.2 | adopted | R8.12 | `AC-6.2-13` | det · E | — |
| REQ-LE-114 | §6.2 | adopted | R8.12 | `AC-6.2-14` | det · E | — |
| REQ-LE-115 | §6.3 | adopted | R8.12 | `AC-6.3-1` | det · E | — |
| REQ-LE-116 | §6.3 | adopted | R8.12 | `AC-6.3-2` | det · E | — |
| REQ-LE-117 | §6.3 | adopted | R8.12 | `AC-6.3-3` | det · E | — |
| REQ-LE-118 | §6.3 | adopted | R8.12 | `AC-6.3-4` | det · E | — |
| REQ-LE-119 | §6.3 | adopted | R8.12 | `AC-6.3-5` | det · E | — |
| REQ-LE-120 | §6.3 | adopted | R8.12 | `AC-6.3-6` | det · E | — |
| REQ-LE-121 | §6.3 | adopted | R8.12 | `AC-6.3-7` | det · E | R8.32 · det · E |
| REQ-LE-122 | §6.3 | adopted | R8.12 | `AC-6.3-8` | det · E | — |
| REQ-LE-123 | §6.3 | adopted | R8.12 | `AC-6.3-9` | det · E | HUMAN-H24 · agt · P; R8.33 · det · P |
| REQ-LE-124 | §6.3 | adopted | R8.12 | `AC-6.3-10` | det · E | — |
| REQ-LE-125 | §6.4 | adopted | R8.32 | `AC-6.4-1` | det+agt · P | — |
| REQ-LE-126 | §6.4 | adopted | R8.32 | `AC-6.4-2` | det · E | — |
| REQ-LE-127 | §6.4 | adopted | R8.32 | `AC-6.4-3` | det · E | HUMAN-H24 · agt · P |
| REQ-LE-128 | §6.4 | adopted | R8.29 | `AC-6.4-4` | det · E | — |
| REQ-LE-129 | §6.4 | adopted (alias of REQ-LC-206) — v0.1 merged-with (RV-11) | R8.29 | `AC-6.4-5` | det · E | — |
| REQ-LE-130 | §6.4 | adopted | R8.32 | `AC-6.4-6` | det · E | — |
| REQ-LE-131 | §6.4 | adopted | R8.32 | `AC-6.4-7` | det · P | — |
| REQ-LE-132 | §6.4 | adopted | R8.32 | `AC-6.4-8` | det · E | — |
| REQ-LE-133 | §6.4 | adopted | R8.32 | `AC-6.4-9` | det · P | — |
| REQ-LE-134 | §6.4 | adopted | GATE-G45 | `AC-6.4-10` | det+agt · E | — |
| REQ-LE-135 | §6.4 | adopted | GATE-G45 | `AC-6.4-11` | det+agt · E | — |
| REQ-LE-136 | §6.4 | adopted | R8.32 | `AC-6.4-12` | agt · D | — |
| REQ-LE-137 | §6.5 | adopted | HUMAN-H25 | `AC-6.5-1` | agt · P | — |
| REQ-LE-138 | §6.5 | adopted | GATE-G40 | `AC-6.5-2` | det · E | — |
| REQ-LE-139 | §6.5 | adopted | GATE-G45 | `AC-6.5-3` | det · E | — |
| REQ-LE-140 | §6.5 | adopted | R8.33 | `AC-6.5-4` | det · E | — |
| REQ-LE-141 | §6.5 | adopted (alias of REQ-LD-155) | R8.25 | `AC-6.5-5` | det · E | R8.27 · det · P |
| REQ-LE-142 | §6.5 | adopted | HUMAN-H25 | `AC-6.5-6` | det+agt · P | — |
| REQ-LE-143 | §6.5 | adopted | R8.29 | `AC-6.5-7` | det · E | R8.33 · det · E |
| REQ-LE-144 | §6.5 | adopted | HUMAN-H25 | `AC-6.5-8` | agt · P | — |
| REQ-LE-145 | §6.5 | adopted | R8.29 | `AC-6.5-9` | det · E | — |
| REQ-LE-146 | §6.5 | adopted | R8.33 | `AC-6.5-10` | det · E | — |
| REQ-LE-147 | §6.5 | adopted | R8.33 | `AC-6.5-11` | agt · D | — |
| REQ-LE-148 | §6.5 | adopted | GATE-G40 | `AC-6.5-12` | det · E | — |
| REQ-LH-001 | §7.10 | adopted | GATE-G40 | `AC-7.10-1` | det · E | — |
| REQ-LH-002 | §7.10 | adopted | GATE-G40 | `AC-7.10-2` | det+agt · E | — |
| REQ-LH-003 | §7.10 | adopted | R8.1 | `AC-7.10-3` | det · E | — |
| REQ-LH-004 | §7.10 | adopted | R8.1 | `AC-7.10-4` | det · E | — |
| REQ-LH-005 | §7.10 | adopted | R8.1 | `AC-7.10-5` | det · E | — |
| REQ-LH-006 | §7.10 | adopted | R8.1 | `AC-7.10-6` | det · E | — |
| REQ-LH-007 | §7.10 | adopted | GATE-G40 | `AC-7.10-7` | det+agt · E | — |
| REQ-LH-008 | §7.10 | adopted | CAP8.1 | `AC-7.10-8` | det · E | — |
| REQ-LH-009 | §7.10 | adopted | CAP8.1 | `AC-7.10-9` | det · E | — |
| REQ-LH-010 | §7.10 | adopted | GATE-G40 | `AC-7.10-10` | det · E | — |
| REQ-LH-011 | §7.10 | adopted | GATE-G40 | `AC-7.10-11` | det · E | — |
| REQ-LH-012 | §7.10 | adopted | R8.1 | `AC-7.10-12` | det · E | — |
| REQ-LH-013 | §7.10 | adopted | GATE-G46 | `AC-7.10-13` | det · E | — |
| REQ-LH-014 | §7.10 | adopted | CAP8.2 | `AC-7.10-14` | det · E | — |
| REQ-LH-015 | §7.10 | adopted | HUMAN-H28 | `AC-7.10-15` | det · P | — |
| REQ-LH-016 | §7.10 | adopted | GATE-G45 | `AC-7.10-16` | agt · D | — |
| REQ-LH-017 | §7.10 | adopted | R8.33 | `AC-7.10-17` | det · E | — |
| REQ-LH-018 | §7.10 | adopted | GATE-G48 | `AC-7.10-18` | det · E | — |
| REQ-LH-019 | §7.10 | adopted | R8.32 | `AC-7.10-19` | det · E | — |
| REQ-LH-020 | §7.10 | adopted | R8.30 | `AC-7.10-20` | det+agt · E | — |
| REQ-LH-021 | §7.10 | adopted | R8.9 | `AC-7.10-21` | det · E | — |
| REQ-LH-022 | §7.10 | adopted | R8.11 | `AC-7.10-22` | det · E | — |
| REQ-LH-023 | §7.10 | adopted | R8.7 | `AC-7.10-23` | det · E | R8.19 · det · E |
| REQ-LH-024 | §7.10 | adopted | GATE-G40 | `AC-7.10-24` | det · E | — |
| REQ-LH-025 | §7.10 | adopted | CAP8.1 | `AC-7.10-25` | det · E | — |
| REQ-LH-026 | §7.10 | adopted | R8.1 | `AC-7.10-26` | det · E | — |
| REQ-LH-027 | §7.10 | adopted | GATE-G40 | `AC-7.10-27` | det+agt · E | — |
| REQ-LH-028 | §7.10 | adopted | CAP8.1 | `AC-7.10-28` | det · E | — |
| REQ-LH-029 | §7.10 | adopted | R8.32 | `AC-7.10-29` | agt · D | — |
| REQ-LH-030 | §7.10 | adopted | R8.31 | `AC-7.10-30` | det · E | — |
| REQ-LH-031 | §7.10 | adopted | R8.33 | `AC-7.10-31` | agt · D | — |
| REQ-LH-032 | §7.10 | adopted | GATE-G40 | `AC-7.10-32` | det · E | — |
| REQ-LH-033 | §7.10 | adopted | CAP8.1 | `AC-7.10-33` | det · P | — |
| REQ-LH-034 | §7.10 | adopted | R8.9 | `AC-7.10-34` | det · E | — |
| REQ-LH-035 | §7.10 | adopted | GATE-G42 | `AC-7.10-35` | det+agt · E | — |
| REQ-LH-036 | §7.10 | adopted | GATE-G40 | `AC-7.10-36` | det · E | — |
| REQ-LH-037 | §7.10 | adopted | CAP8.2 | `AC-7.10-37` | det · E | — |
| REQ-LH-038 | §7.10 | adopted | R8.30 | `AC-7.10-38` | det · E | — |
| REQ-LH-039 | §7.10 | adopted | R8.30 | `AC-7.10-39` | det · E | — |
| REQ-LH-040 | §7.10 | adopted | GATE-G44 | `AC-7.10-40` | det+agt · E | — |
| REQ-LH-041 | §7.10 | adopted | R8.5 | `AC-7.10-41` | det · E | — |
| REQ-LH-042 | §7.10 | adopted | R8.27 | `AC-7.10-42` | det · P | — |
| REQ-LH-043 | §7.10 | adopted | R8.36 | `AC-7.10-43` | det · E | — |
| REQ-LH-044 | §7.10 | adopted | R8.12 | `AC-7.10-44` | det · E | — |
| REQ-LH-045 | §7.10 | adopted | R8.32 | `AC-7.10-45` | det · E | — |
| REQ-LH-046 | §7.10 | adopted | GATE-G40 | `AC-7.10-46` | det · E | — |
| REQ-LH-047 | §7.10 | adopted | HUMAN-H22 | `AC-7.10-47` | det · E | — |
| REQ-LH-048 | §7.10 | adopted | CAP8.1 | `AC-7.10-48` | det · E | — |

## Machine check

`/tmp/hh-O4/verify.py` (stdlib; the decomposition's scratch check, not a committed tool) recomputed at writing: every Appendix A id present once in the JSON and once in exactly one contract's primary/alias list or marker REQ coverage; every `acceptance_anchor` and verify anchor present in its file; every `Depends on:` backward; manifest Round-8 rows ↔ files equal. The committed check is R8.1's guard register legs. Re-run after the Phase-4 fold-back (2026-11-30, the fixer's scratch check, not a committed tool): 522/522 ids, each with exactly one primary owner and 0 owner changes; JSON ↔ this file (owner index, register rows, build-contributor table) ↔ contract files agree; every acceptance and verify anchor still resolves.
