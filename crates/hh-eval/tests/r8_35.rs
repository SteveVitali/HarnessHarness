//! R8.35 — the GAP-DX1 estimators (REQ-LA-221) against published and exact
//! reference values that this repository's code did not produce.

use hharness_eval::stats::*;

#[test]
fn la221_newcombe_matches_the_published_table() {
    // Newcombe 1998 (Stat Med 17:873), Table II, method 10: p1 − p2.
    for (p1, p2, lo, hi) in [
        ((56, 70), (48, 80), 52_400, 333_900),
        ((9, 10), (3, 10), 170_500, 809_000),
        ((6, 7), (2, 7), 58_200, 806_200),
        ((5, 56), (0, 29), -38_100, 192_600),
        ((0, 10), (0, 20), -161_100, 277_500),
        ((10, 10), (0, 10), 607_500, 1_000_000),
    ] {
        let got = newcombe(p2, p1, 950_000).unwrap();
        assert!((got.lo - lo).abs() <= 50, "{p1:?} {p2:?} {got:?}");
        assert!((got.hi - hi).abs() <= 50, "{p1:?} {p2:?} {got:?}");
    }
    assert_eq!(newcombe((1, 0), (1, 2), 950_000), None);
}

#[test]
fn la221_the_permutation_test_matches_the_exact_distribution() {
    // Exact one-sided tails of the stratified hypergeometric, k = 8.
    for (strata, exact) in [
        ([(2, 7), (1, 5), (3, 6)], 656),
        ([(2, 4), (1, 4), (3, 4)], 70_866),
        ([(2, 3), (1, 2), (3, 3)], 376_726),
        ([(6, 2), (1, 2), (3, 3)], 890_107),
    ] {
        let p = stratified_permutation_p(&strata, 8, 100_000, "t").unwrap();
        // Four standard deviations of the sampled tail at 100 000 draws, in ppm.
        let sd = (exact as f64 * (1e6 - exact as f64) / 1e5).sqrt();
        assert!((p - exact).abs() as f64 <= 4.0 * sd + 10.0, "{p}");
        // Seeded: the same seed repeats, another seed is another sample.
        assert_eq!(stratified_permutation_p(&strata, 8, 100_000, "t"), Some(p));
    }
    // One draw cannot beat the observed split: (0 + 1) / (1 + 1). Two give
    // 1 / 3, rounded up so that a printed p never understates.
    let zero = |draws| stratified_permutation_p(&[(0, 8); 3], 8, draws, "t");
    assert_eq!((zero(1), zero(2)), (Some(500_000), Some(333_334)));
    assert_eq!(stratified_permutation_p(&[(0, 9)], 8, 9, "t"), None);
}

#[test]
fn la221_the_bootstrap_resamples_inside_each_stratum_and_arm() {
    // No spread inside any cell: every resample repeats the point. A pooled
    // or between-task resample would spread.
    let fixed = [(0, 8), (8, 8), (0, 0)];
    let got = stratified_bootstrap(&fixed, 8, 950_000, 2_000, "t").unwrap();
    assert_eq!((got.lo, got.hi), (333_333, 333_333));
    let got = stratified_bootstrap(&[(2, 7), (1, 5), (3, 6)], 8, 950_000, 10_000, "t").unwrap();
    // The normal approximation puts the half-width near 24 points.
    assert!(got.lo < 500_000 && got.hi > 500_000, "{got:?}");
    assert!((got.hi - got.lo - 476_000).abs() < 60_000, "{got:?}");
    assert_eq!(stratified_bootstrap(&fixed, 8, 950_000, 0, "t"), None);
    assert_eq!((ratio_ppm(1, 3), ratio_ppm(-1, 3)), (333_333, -333_333));
}

#[test]
fn la221_the_task_bootstrap_interpolates_between_ranks() {
    // Two tasks, two draws: the sorted means differ by 0, .5 or 1, and the
    // inclusive rule reports 95 % of that. A nearest-rank rule reports all.
    let widths = (0..40).map(|i| {
        let (mean, i) = task_bootstrap(&[0, 1_000_000], 950_000, 2, &format!("{i}")).unwrap();
        assert_eq!(mean, 500_000);
        i.hi - i.lo
    });
    let widths: std::collections::BTreeSet<i64> = widths.collect();
    assert_eq!(widths, [0, 475_000, 950_000].into());
    assert_eq!(task_bootstrap(&[], 950_000, 2, "t"), None);
}
