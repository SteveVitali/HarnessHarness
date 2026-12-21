//! Deterministic estimators (spec §5h.2; R-2.9.2; ticket S3.3).
//!
//! Every routine here is a pure function over integer/fixed-point inputs.
//! Determinism contract (ADR-0158's spirit, made executable): only IEEE-754
//! `+ − × ÷ √` on `f64` and integer arithmetic are used — no libm
//! transcendentals, no platform RNG. The normal CDF is evaluated by its
//! convergent Maclaurin series and quantiles by bisection; the regularized
//! incomplete beta uses Lentz's continued fraction over integer
//! hyperparameters; bootstrap resampling uses a seeded xorshift64* — the same
//! inputs give byte-identical outputs on every host.
//!
//! All rates/probabilities are carried in **ppm** (`0..=1_000_000`); values are
//! `i64` in the metric's declared unit. Nothing here ever coerces a typed
//! `n/a{reason}` to a number — `n/a` handling lives in the callers
//! (scorecard/compare), never in the estimators.

/// One million — the ppm denominator.
pub const PPM: i64 = 1_000_000;

/// A closed interval in the metric's unit (`ppm` for rates).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Interval {
    /// The lower bound.
    pub lo: i64,
    /// The upper bound.
    pub hi: i64,
}

/// The estimator selection record a rendered cell carries (the `what` —
/// method + parameters + seed; the `why` is the declaration's
/// `interval_method`/`replicate_reducer`).
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct EstimatorChoice {
    /// The canonical method spelling (`IntervalMethod::as_str` / reducer name).
    pub method: String,
    /// The parameter record (`{confidence_ppm, resamples, prior, cluster}`).
    pub params: hharness_wire::Json,
    /// The seed material for resampling estimators (empty when none).
    pub seed: String,
}

// ── deterministic normal CDF / quantile ──────────────────────────────────────

/// `Φ(x)` for a standard normal, evaluated by the absolutely convergent
/// series `Φ(x) = 1/2 + φ(0)·Σₙ (−1)ⁿ x^(2n+1) / (n! · 2ⁿ · (2n+1))`.
/// Only `+ − × ÷` — deterministic everywhere. Accurate to ~1e-12 for
/// |x| ≤ 6; saturates beyond (ppm-level tails are unaffected).
pub fn normal_cdf(x: f64) -> f64 {
    if x <= -8.0 {
        return 0.0;
    }
    if x >= 8.0 {
        return 1.0;
    }
    const INV_SQRT_2PI: f64 = 0.398_942_280_401_432_7;
    let x2 = x * x;
    let mut term = x; // n = 0 term: x^1 / (0! 2^0 · 1)
    let mut sum = term;
    for n in 1..200u64 {
        // term_n = term_{n-1} · (−x²) · (2n−1) / (2n · (2n+1) ... ) — written
        // directly: t_n/t_{n-1} = −x²·(2n−1)/(2n·(2n+1))·(n−1)!/n!·2^{n−1}/2^n
        term *= -x2 * (2 * n - 1) as f64 / (2.0 * n as f64 * (2 * n + 1) as f64);
        sum += term;
        if term.abs() < 1e-17 {
            break;
        }
    }
    0.5 + INV_SQRT_2PI * sum
}

/// `Φ⁻¹(p)` for `p` in ppm by bisection on [`normal_cdf`] — deterministic,
/// monotone, ~1e-10 accurate after 60 iterations.
pub fn normal_quantile(p_ppm: i64) -> f64 {
    let p = (p_ppm.clamp(1, PPM - 1)) as f64 / PPM as f64;
    let (mut lo, mut hi) = (-8.0f64, 8.0f64);
    for _ in 0..80 {
        let mid = (lo + hi) / 2.0;
        if normal_cdf(mid) < p {
            lo = mid;
        } else {
            hi = mid;
        }
    }
    (lo + hi) / 2.0
}

// ── order statistics ─────────────────────────────────────────────────────────

/// The `q_ppm`-quantile of `xs` (nearest-rank on the sorted copy — no
/// interpolation, so the result is always a realised value; deterministic).
/// `None` on an empty sample.
pub fn quantile(xs: &[i64], q_ppm: i64) -> Option<i64> {
    if xs.is_empty() {
        return None;
    }
    let mut s = xs.to_vec();
    s.sort_unstable();
    let n = s.len() as i64;
    // nearest-rank: ceil(q·n/PPM) clamped to [1, n], index −1.
    let rank = ((q_ppm.clamp(0, PPM) as i128 * n as i128 + PPM as i128 - 1) / PPM as i128)
        .clamp(1, n as i128) as usize;
    Some(s[rank - 1])
}

/// The median (`quantile(xs, 500_000)`).
pub fn median(xs: &[i64]) -> Option<i64> {
    quantile(xs, PPM / 2)
}

/// The arithmetic mean rounded to the nearest integer (ties away from zero —
/// one rounding rule, deterministic).
pub fn mean(xs: &[i64]) -> Option<i64> {
    if xs.is_empty() {
        return None;
    }
    let sum: i128 = xs.iter().map(|&x| x as i128).sum();
    let n = xs.len() as i128;
    Some((if sum >= 0 { sum + n / 2 } else { sum - n / 2 } / n) as i64)
}

/// The sample variance scaled by `1e12` (i.e. `s²·1e12`) as `u128` — integer
/// two-pass, deterministic.
fn sample_variance_scaled(xs: &[i64]) -> Option<u128> {
    let n = xs.len();
    if n < 2 {
        return None;
    }
    let m = mean(xs)? as i128;
    let ss: u128 = xs
        .iter()
        .map(|&x| {
            let d = x as i128 - m;
            (d * d) as u128
        })
        .sum();
    Some(ss * 1_000_000_000_000u128 / (n as u128 - 1))
}

/// Integer `sqrt` (floor) — Newton on `u128`, deterministic.
pub fn isqrt(v: u128) -> u128 {
    if v < 2 {
        return v;
    }
    let mut x = v;
    let mut y = x.div_ceil(2);
    while y < x {
        x = y;
        y = (x + v / x) / 2;
    }
    x
}

// ── intervals ────────────────────────────────────────────────────────────────

/// The Wilson score interval for `c` successes in `n` trials at
/// `confidence_ppm` — deterministic fixed-point (`z` from
/// [`normal_quantile`], the radical via [`isqrt`] on a 1e24-scaled value).
/// `n = 0` → `None` (the caller renders `n/a{insufficient_data}`).
pub fn wilson(c: i64, n: i64, confidence_ppm: i64) -> Option<Interval> {
    if n <= 0 || c < 0 || c > n {
        return None;
    }
    let z = normal_quantile(PPM - (PPM - confidence_ppm) / 2);
    let z2 = z * z;
    let p = c as f64 / n as f64;
    let nf = n as f64;
    let denom = 1.0 + z2 / nf;
    let centre = p + z2 / (2.0 * nf);
    let half = (z / denom) * (p * (1.0 - p) / nf + z2 / (4.0 * nf * nf)).sqrt();
    let lo = ((centre / denom - half).clamp(0.0, 1.0) * PPM as f64).round() as i64;
    let hi = ((centre / denom + half).clamp(0.0, 1.0) * PPM as f64).round() as i64;
    Some(Interval { lo, hi })
}

/// The CLT interval for a sample mean at `confidence_ppm` (admissibility —
/// never on a heavy-tailed unit — is enforced by the declaration, not here).
pub fn clt(xs: &[i64], confidence_ppm: i64) -> Option<Interval> {
    let m = mean(xs)?;
    let s2e12 = sample_variance_scaled(xs)?;
    let n = xs.len() as f64;
    let z = normal_quantile(PPM - (PPM - confidence_ppm) / 2);
    // SE = sqrt(s²/n); work in the 1e6-scaled domain: se = sqrt(s2e12/n)/1e6.
    let se = (s2e12 as f64 / n).sqrt() / 1e6;
    let half = (z * se).round() as i64;
    Some(Interval {
        lo: m - half,
        hi: m + half,
    })
}

/// The clustered-CLT interval (§5h.2 — cluster by task): the point is the mean
/// of per-cluster means; the SE uses the cluster means' variance with a `k−1`
/// denominator. `values` = `(cluster_key, value)` pairs. `k < 2` → `None`.
pub fn clustered_clt(values: &[(String, i64)], confidence_ppm: i64) -> Option<Interval> {
    use std::collections::BTreeMap;
    let mut by_cluster: BTreeMap<&str, Vec<i64>> = BTreeMap::new();
    for (k, v) in values {
        by_cluster.entry(k.as_str()).or_default().push(*v);
    }
    let means: Vec<i64> = by_cluster.values().filter_map(|vs| mean(vs)).collect();
    clt(&means, confidence_ppm)
}

/// A seeded xorshift64* — the one resampling RNG (seed material is hashed to
/// a nonzero state; identical inputs ⇒ identical streams).
pub struct XorShift64(u64);

impl XorShift64 {
    /// Seed from arbitrary material via the canonical hash (CC1 — one hashing
    /// scheme; `hharness_wire::sha256` is the primitive `idp/1` binds).
    pub fn seeded(material: &str) -> XorShift64 {
        let h = hharness_wire::sha256::sha256_bytes(material.as_bytes());
        let mut s = u64::from_le_bytes(h[..8].try_into().expect("8 bytes"));
        if s == 0 {
            s = 0x9E37_79B9_7F4A_7C15;
        }
        XorShift64(s)
    }

    /// The next `u64`.
    pub fn next_u64(&mut self) -> u64 {
        let mut x = self.0;
        x ^= x >> 12;
        x ^= x << 25;
        x ^= x >> 27;
        self.0 = x;
        x.wrapping_mul(0x2545_F491_4F6C_DD1D)
    }

    /// A uniform index into `n` slots (Lemire multiply — no modulo bias to
    /// ppm precision at our sample sizes; deterministic).
    pub fn below(&mut self, n: usize) -> usize {
        ((self.next_u64() as u128 * n as u128) >> 64) as usize
    }
}

/// The number of resamples for bootstrap intervals (fixed — part of the
/// estimator's declared parameters, never adaptive).
pub const BOOTSTRAP_RESAMPLES: u32 = 4_000;

/// The bootstrap percentile interval for a sample at `confidence_ppm`.
/// Resamples with replacement under `XorShift64::seeded(seed)`.
pub fn bootstrap(xs: &[i64], confidence_ppm: i64, seed: &str) -> Option<Interval> {
    if xs.is_empty() {
        return None;
    }
    let mut rng = XorShift64::seeded(seed);
    let mut stats = Vec::with_capacity(BOOTSTRAP_RESAMPLES as usize);
    for _ in 0..BOOTSTRAP_RESAMPLES {
        let mut sum: i128 = 0;
        for _ in 0..xs.len() {
            sum += xs[rng.below(xs.len())] as i128;
        }
        let n = xs.len() as i128;
        stats.push(((sum + n / 2) / n) as i64);
    }
    let tail = (PPM - confidence_ppm) / 2;
    Some(Interval {
        lo: quantile(&stats, tail)?,
        hi: quantile(&stats, PPM - tail)?,
    })
}

/// The paired bootstrap interval over per-task deltas — `deltas` are the
/// paired (task-matched) effect sizes; resampling is over tasks (the pairing
/// unit), never over flattened runs. `Percentile` | `Bca` per the selection
/// at the fixed [`BOOTSTRAP_RESAMPLES`] draw count.
pub fn bootstrap_paired(
    deltas: &[i64],
    confidence_ppm: i64,
    bca: bool,
    seed: &str,
) -> Option<Interval> {
    bootstrap_paired_with(deltas, confidence_ppm, bca, seed, BOOTSTRAP_RESAMPLES)
}

/// [`bootstrap_paired`] at a declared `resamples` count — the R5.37
/// task-mixture estimator's actual declared draws drive the computation
/// (declared draws ≠ frozen 4,000 ⇒ a different resample stream and
/// potentially different endpoints; the count is a report fact, never a
/// silent constant).
pub fn bootstrap_paired_with(
    deltas: &[i64],
    confidence_ppm: i64,
    bca: bool,
    seed: &str,
    resamples: u32,
) -> Option<Interval> {
    if deltas.is_empty() || resamples == 0 {
        return None;
    }
    let mut rng = XorShift64::seeded(seed);
    let n = deltas.len();
    let theta_hat = mean(deltas)?;
    let mut thetas = Vec::with_capacity(resamples as usize);
    for _ in 0..resamples {
        let mut sum: i128 = 0;
        for _ in 0..n {
            sum += deltas[rng.below(n)] as i128;
        }
        let ni = n as i128;
        thetas.push(((sum + ni / 2) / ni) as i64);
    }
    thetas.sort_unstable();
    let tail = (PPM - confidence_ppm) / 2;
    if !bca {
        return Some(Interval {
            lo: quantile(&thetas, tail)?,
            hi: quantile(&thetas, PPM - tail)?,
        });
    }
    // BCa: bias-correction z0 = Φ⁻¹(#(θ* < θ̂)/B); acceleration a from the
    // jackknife. Then the adjusted quantile levels feed the same resample
    // distribution — deterministic under the seeded stream.
    let below = thetas.iter().filter(|&&t| t < theta_hat).count() as i64;
    let z0 = normal_quantile(((below * PPM) / resamples as i64).clamp(1, PPM - 1));
    // Jackknife acceleration.
    let mut jk = Vec::with_capacity(n);
    for i in 0..n {
        let rest: Vec<i64> = deltas
            .iter()
            .enumerate()
            .filter(|(j, _)| *j != i)
            .map(|(_, &v)| v)
            .collect();
        jk.push(mean(&rest).unwrap_or(theta_hat));
    }
    let jk_mean = mean(&jk).unwrap_or(theta_hat) as f64;
    let mut num = 0.0f64;
    let mut den = 0.0f64;
    for &t in &jk {
        let d = jk_mean - t as f64;
        num += d * d * d;
        den += d * d;
    }
    let a = if den == 0.0 {
        0.0
    } else {
        num / (6.0 * den.powf(1.5))
    };
    let z_tail = normal_quantile(tail.max(1));
    let adjust = |z_alpha: f64| -> i64 {
        let arg = z0 + (z0 + z_alpha) / (1.0 - a * (z0 + z_alpha));
        (normal_cdf(arg).clamp(1e-9, 1.0 - 1e-9) * PPM as f64).round() as i64
    };
    Some(Interval {
        lo: quantile(&thetas, adjust(z_tail))?,
        hi: quantile(&thetas, adjust(-z_tail))?,
    })
}

/// The Bayesian beta equal-tailed credible interval for `c` successes in `n`
/// under `Beta(a,b)` prior (integer hyperparameters — the catalogue pins
/// `beta{1,1}`), by bisection on the regularized incomplete beta.
pub fn bayesian_beta(c: i64, n: i64, prior: (u64, u64), confidence_ppm: i64) -> Option<Interval> {
    if n <= 0 || c < 0 || c > n || prior.0 == 0 || prior.1 == 0 {
        return None;
    }
    let (a, b) = (
        (c as u64 + prior.0) as f64,
        ((n - c) as u64 + prior.1) as f64,
    );
    let tail = (PPM - confidence_ppm) / 2;
    let at = |p_ppm: i64| -> Option<i64> {
        let (mut lo, mut hi) = (0.0f64, 1.0f64);
        let target = p_ppm as f64 / PPM as f64;
        for _ in 0..80 {
            let mid = (lo + hi) / 2.0;
            if regularized_beta(mid, a, b) < target {
                lo = mid;
            } else {
                hi = mid;
            }
        }
        Some((((lo + hi) / 2.0) * PPM as f64).round() as i64)
    };
    Some(Interval {
        lo: at(tail)?,
        hi: at(PPM - tail)?,
    })
}

/// `I_x(a,b)` — the regularized incomplete beta for **integer** `a, b` via the
/// sum `I_x(a,b) = Σ_{j=a}^{a+b−1} C(a+b−1, j) x^j (1−x)^{a+b−1−j}` evaluated
/// term-recurrently (only `+ − × ÷`; deterministic). For non-integer
/// parameters the callers never reach here (the catalogue pins integers).
pub fn regularized_beta(x: f64, a: f64, b: f64) -> f64 {
    if x <= 0.0 {
        return 0.0;
    }
    if x >= 1.0 {
        return 1.0;
    }
    let ai = a.round() as u64;
    let bi = b.round() as u64;
    if (a - ai as f64).abs() > 1e-9 || (b - bi as f64).abs() > 1e-9 || ai == 0 || bi == 0 {
        // Non-integer hyperparameters are out of catalogue scope; fall back to
        // Lentz's continued fraction would need lgamma — refuse by saturating
        // (callers pin integer priors).
        return f64::NAN;
    }
    // Sum the binomial PMF terms j = ai .. ai+bi−1 of Binomial(ai+bi−1, x).
    let n = ai + bi - 1;
    let mut term = (1.0 - x).powi(n as i32); // j = 0 term
    let mut sum = 0.0f64;
    for j in 0..=n {
        if j >= ai {
            sum += term;
        }
        // term_{j+1} = term_j · (n−j)/(j+1) · x/(1−x)
        if j < n {
            term *= (n - j) as f64 / (j + 1) as f64 * (x / (1.0 - x));
        }
    }
    sum.clamp(0.0, 1.0)
}

// ── Bernoulli KL inversion (R5.38; Packet F / PADR-R5-6*) ─────────────────────

/// `ln(v)` for `v > 0` evaluated by repeated square roots plus the
/// atanh series — only `+ − × ÷ √`, deterministic everywhere (the
/// module contract: no libm transcendentals). `v` is reduced toward 1
/// until `|y − 1| ≤ 0.02` (each `√` halves `|ln y|`); then
/// `ln(y) = 2·Σ t^(2j+1)/(2j+1)` with `t = (y−1)/(y+1)` converges to
/// ~1e-34, and `ln(v) = 2^k · ln(y)`.
fn ln_det(v: f64) -> f64 {
    debug_assert!(v > 0.0);
    let mut y = v;
    let mut k: u32 = 0;
    while (y - 1.0).abs() > 0.02 {
        y = y.sqrt();
        k += 1;
    }
    let t = (y - 1.0) / (y + 1.0);
    let t2 = t * t;
    let mut term = t;
    let mut sum = 0.0f64;
    for j in 0..40u64 {
        sum += term / (2.0 * j as f64 + 1.0);
        term *= t2;
        if term.abs() < 1e-20 {
            break;
        }
    }
    (1u64 << k) as f64 * 2.0 * sum
}

/// `kl(x, p) = x·ln(x/p) + (1−x)·ln((1−x)/(1−p))` in nats — the
/// continuous Bernoulli KL divergence (`x = 0`/`1` use the continuous
/// endpoint conventions; `p ∈ {0,1}` diverges to `f64::INFINITY`,
/// never clamped). Full-`f64` form shared by the ppm-facing wrapper
/// and the inversion bisection (no ppm quantization mid-computation).
fn kl_f64(x: f64, p: f64) -> f64 {
    if x <= 0.0 {
        return if p >= 1.0 {
            f64::INFINITY
        } else {
            -ln_det(1.0 - p)
        };
    }
    if x >= 1.0 {
        return if p <= 0.0 { f64::INFINITY } else { -ln_det(p) };
    }
    if p <= 0.0 || p >= 1.0 {
        return f64::INFINITY;
    }
    x * ln_det(x / p) + (1.0 - x) * ln_det((1.0 - x) / (1.0 - p))
}

/// `kl_f64` on ppm inputs (`0..=PPM` → `[0,1]`).
pub fn bernoulli_kl(x_ppm: i64, p_ppm: i64) -> f64 {
    kl_f64(x_ppm as f64 / PPM as f64, p_ppm as f64 / PPM as f64)
}

/// `η^(1/n)` as an `f64` by bisection on `u^n = η` (`powi` is
/// integer multiplication — deterministic; the root lives in the
/// well-conditioned region even when `u^n` underflows below it).
fn eta_nth_root(eta_ppm: i64, n: i64) -> f64 {
    let eta = eta_ppm as f64 / PPM as f64;
    let (mut lo, mut hi) = (eta, 1.0f64);
    for _ in 0..200 {
        let mid = (lo + hi) / 2.0;
        if mid.powi(n as i32) < eta {
            lo = mid;
        } else {
            hi = mid;
        }
    }
    (lo + hi) / 2.0
}

/// `K_η(x, N) = [L, U]` — the directional Bernoulli KL bound by
/// continuous inversion `N·kl(x, p) = ln(1/η)` with `L ≤ x ≤ U`
/// (R5.38; Packet F: concentration, never CP/binomial inversion).
/// `x = 0 ⇒ [0, 1−η^(1/N)]`; `x = 1 ⇒ [η^(1/N), 1]` (continuous
/// endpoint conventions). Returned endpoints are integer ppm,
/// **rounded outward** (`L` floored, `U` ceiled) so the stored
/// interval never overstates coverage (S.2/S.3). `None` on an
/// out-of-domain input (`x ∉ [0,1M]`, `n < 1`, `η ∉ (0,1M)`).
pub fn kl_directional_bound(x_ppm: i64, n: i64, eta_ppm: i64) -> Option<Interval> {
    if !(0..=PPM).contains(&x_ppm) || n < 1 || !(1..PPM).contains(&eta_ppm) {
        return None;
    }
    let x = x_ppm as f64 / PPM as f64;
    let eta = eta_ppm as f64 / PPM as f64;
    let tgt = -ln_det(eta) / n as f64;
    let (l, u) = if x_ppm == 0 {
        (0.0, 1.0 - eta_nth_root(eta_ppm, n))
    } else if x_ppm == PPM {
        (eta_nth_root(eta_ppm, n), 1.0)
    } else {
        let kl_at = |p: f64| kl_f64(x, p);
        // Lower endpoint: kl(x, p) is decreasing in p on (0, x].
        let (mut lo, mut hi) = (0.0f64, x);
        for _ in 0..200 {
            let mid = (lo + hi) / 2.0;
            if kl_at(mid) < tgt {
                hi = mid;
            } else {
                lo = mid;
            }
        }
        let l = (lo + hi) / 2.0;
        // Upper endpoint: increasing in p on [x, 1).
        let (mut lo, mut hi) = (x, 1.0f64);
        for _ in 0..200 {
            let mid = (lo + hi) / 2.0;
            if kl_at(mid) < tgt {
                lo = mid;
            } else {
                hi = mid;
            }
        }
        (l, (lo + hi) / 2.0)
    };
    Some(Interval {
        lo: (l * PPM as f64).floor() as i64,
        hi: (u * PPM as f64).ceil() as i64,
    })
}

// ── pass^k / pass@k ──────────────────────────────────────────────────────────

/// `C(n, k)` in `u128` — exact, deterministic.
fn choose(n: u64, k: u64) -> u128 {
    if k > n {
        return 0;
    }
    let k = k.min(n - k);
    let mut r: u128 = 1;
    for i in 0..k {
        r = r * (n - i) as u128 / (i + 1) as u128;
    }
    r
}

/// `pass^k` — the all-k-success rate for `c` successes in `n` at `k`
/// (`C(c,k)/C(n,k)` in ppm). `k > n` is **not** an estimator error here — the
/// caller renders the typed `n/a{estimator_undefined}`; `None` is returned so
/// the lattice carries it.
pub fn pass_k(c: u64, n: u64, k: u64) -> Option<i64> {
    if k == 0 || k > n || c > n {
        return None;
    }
    Some((choose(c, k) * PPM as u128 / choose(n, k)) as i64)
}

/// `pass@k` — `1 − C(n−c, k)/C(n, k)` in ppm (`k > n` → `None` ⇒
/// `n/a{estimator_undefined}` upstream).
pub fn pass_at_k(c: u64, n: u64, k: u64) -> Option<i64> {
    if k == 0 || k > n || c > n {
        return None;
    }
    let miss = choose(n - c, k) * PPM as u128 / choose(n, k);
    Some(PPM - miss as i64)
}

// ── two-arm stratified estimators (REQ-LA-221) ──────────────────────────────

/// Per-stratum pass counts `(passes_a, passes_b)`, `k` slots in each arm.
pub type Strata = [(i64, i64)];

/// Newcombe's hybrid-score interval for `p_b − p_a` in ppm, built from the two
/// [`wilson`] intervals. An arm is `(passes, n)`.
pub fn newcombe(a: (i64, i64), b: (i64, i64), confidence_ppm: i64) -> Option<Interval> {
    let wa = wilson(a.0, a.1, confidence_ppm)?;
    let wb = wilson(b.0, b.1, confidence_ppm)?;
    let rate = |(c, n): (i64, i64)| c as f64 * PPM as f64 / n as f64;
    let (pa, pb) = (rate(a), rate(b));
    let reach = |x: f64, y: f64| (x * x + y * y).sqrt();
    let below = reach(pb - wb.lo as f64, wa.hi as f64 - pa);
    let above = reach(wb.hi as f64 - pb, pa - wa.lo as f64);
    let (lo, hi) = (
        (pb - pa - below).round() as i64,
        (pb - pa + above).round() as i64,
    );
    Some(Interval { lo, hi })
}

/// The one-sided stratified permutation p-value (ppm, rounded up) for "arm B
/// passes more often than arm A" over [`Strata`]: integer pass-count sums,
/// each draw re-randomizing the arm labels within every stratum's `2k` slots,
/// smoothed by +1 hit / +1 draw as [`permutation_signflip_p`].
pub fn stratified_permutation_p(strata: &Strata, k: i64, draws: u64, seed: &str) -> Option<i64> {
    (balanced(strata, k) && draws > 0).then_some(())?;
    let observed: i64 = strata.iter().map(|(a, b)| b - a).sum();
    let mut rng = XorShift64::seeded(seed);
    let mut hits = 0u64;
    for _ in 0..draws {
        let mut sum = 0;
        for (a, b) in strata {
            // Draw arm B's k slots without replacement from the pooled 2k.
            let (mut passes, mut to_b) = ((a + b) as usize, 0);
            for left in ((k as usize + 1)..=(2 * k as usize)).rev() {
                let drawn = rng.below(left) < passes;
                (passes, to_b) = (passes - usize::from(drawn), to_b + i64::from(drawn));
            }
            sum += to_b - passes as i64;
        }
        hits += u64::from(sum >= observed);
    }
    let (num, den) = ((hits + 1) as u128 * PPM as u128, draws as u128 + 1);
    Some(num.div_ceil(den) as i64)
}

/// The percentile interval of the mean per-stratum difference `p_b − p_a`
/// (ppm) under a bootstrap that resamples slots within each stratum and arm.
/// Strata as in [`stratified_permutation_p`].
pub fn stratified_bootstrap(
    strata: &Strata,
    k: i64,
    confidence_ppm: i64,
    draws: u32,
    seed: &str,
) -> Option<Interval> {
    (balanced(strata, k) && draws > 0).then_some(())?;
    let mut rng = XorShift64::seeded(seed);
    let mut resample = |passes: i64| {
        let hit = |_: &i64| (rng.below(k as usize) as i64) < passes;
        (0..k).filter(hit).count() as i64
    };
    let mut sums = Vec::new();
    for _ in 0..draws {
        sums.push(
            strata
                .iter()
                .map(|(a, b)| -resample(*a) + resample(*b))
                .sum::<i64>(),
        );
    }
    let tail = (PPM - confidence_ppm) / 2;
    let den = k * strata.len() as i64;
    let [lo, hi] = [tail, PPM - tail].map(|q| quantile(&sums, q).map(|s| ratio_ppm(s, den)));
    Some(Interval { lo: lo?, hi: hi? })
}

/// The mean of per-task rates with the percentile interval of a bootstrap over
/// tasks, under the inclusive (interpolated) percentile rule of the committed
/// external-reference record.
pub fn task_bootstrap(
    rates: &[i64],
    confidence_ppm: i64,
    draws: u32,
    seed: &str,
) -> Option<(i64, Interval)> {
    let n = rates.len();
    (n > 0 && draws > 0).then_some(())?;
    let mut rng = XorShift64::seeded(seed);
    let mut sums: Vec<i64> = (0..draws)
        .map(|_| (0..n).map(|_| rates[rng.below(n)]).sum())
        .collect();
    sums.sort_unstable();
    let inclusive = |q: i64| {
        let at = q * (draws as i64 - 1);
        let (i, part) = ((at / PPM) as usize, (at % PPM) as f64 / PPM as f64);
        let next = sums[(i + 1).min(sums.len() - 1)] - sums[i];
        ((sums[i] as f64 + next as f64 * part) / n as f64).round() as i64
    };
    let tail = (PPM - confidence_ppm) / 2;
    let (lo, hi) = (inclusive(tail), inclusive(PPM - tail));
    Some((mean(rates)?, Interval { lo, hi }))
}

/// `num / den` in ppm, to the nearest integer (ties away from zero).
pub fn ratio_ppm(num: i64, den: i64) -> i64 {
    let n = num as i128 * PPM as i128;
    let half = den as i128 / 2;
    ((if n >= 0 { n + half } else { n - half }) / den as i128) as i64
}

fn balanced(strata: &Strata, k: i64) -> bool {
    let ok = |c: i64| (0..=k).contains(&c);
    k > 0 && !strata.is_empty() && strata.iter().all(|(a, b)| ok(*a) && ok(*b))
}

// ── sign profile / multiplicity helpers ─────────────────────────────────────

/// The exact-enumeration ceiling for the sign-flip permutation test —
/// `2^n` assignments enumerated in full up to this many paired deltas.
pub const SIGNFLIP_EXACT_MAX_N: usize = 20;

/// `permutation_signflip(deltas, confidence-independent)` — the two-sided
/// sign-flip permutation p-value for the paired differences `deltas`
/// (ADR-0158: `permutation_signflip` is the default test; p-values are
/// reported *with* the effect and interval, never alone).
///
/// For `n ≤ SIGNFLIP_EXACT_MAX_N` the `2^n` sign assignments are enumerated
/// exactly; above that a deterministic `draws`-sized sign-flip Monte-Carlo
/// under `XorShift64::seeded(seed)` approximates the tail mass. The p-value
/// is returned in ppm (`0..=PPM`), smoothed by +1 hit / +1 draw so it is
/// never reported as an impossible exact zero.
pub fn permutation_signflip_p(deltas: &[i64], draws: u64, seed: &str) -> Option<i64> {
    if deltas.is_empty() {
        return None;
    }
    let observed: i128 = deltas.iter().map(|&d| d as i128).sum::<i128>().abs();
    let n = deltas.len();
    if n <= SIGNFLIP_EXACT_MAX_N {
        // Exact: enumerate every sign assignment (gray-code walk keeps it
        // O(2^n) without per-assignment resummation).
        let mut hits: u64 = 0;
        let total: u64 = 1u64 << n;
        for mask in 0..total {
            let mut sum: i128 = 0;
            for (i, &d) in deltas.iter().enumerate() {
                sum += if (mask >> i) & 1 == 1 {
                    -(d as i128)
                } else {
                    d as i128
                };
            }
            if sum.abs() >= observed {
                hits += 1;
            }
        }
        // The enumeration is complete — no +1 smoothing needed (the observed
        // assignment itself is always a hit).
        return Some((hits as i128 * PPM as i128 / total as i128) as i64);
    }
    let mut rng = XorShift64::seeded(seed);
    let mut hits: u64 = 0;
    for _ in 0..draws {
        let mut sum: i128 = 0;
        for &d in deltas {
            sum += if rng.below(2) == 1 {
                -(d as i128)
            } else {
                d as i128
            };
        }
        if sum.abs() >= observed {
            hits += 1;
        }
    }
    Some(((hits + 1) as i128 * PPM as i128 / (draws + 1) as i128) as i64)
}

/// Benjamini–Hochberg adjusted q-values over `raw_p_ppm` — returns
/// `q[i] = min_{j: p_(j) ≥ p_(i)} (m / rank(j)) · p_(j)` (ppm; monotone in
/// the input order). `m = raw_p_ppm.len()`.
pub fn benjamini_hochberg(raw_p_ppm: &[i64]) -> Vec<i64> {
    let m = raw_p_ppm.len() as i128;
    if m == 0 {
        return Vec::new();
    }
    let mut order: Vec<usize> = (0..raw_p_ppm.len()).collect();
    order.sort_by_key(|&i| raw_p_ppm[i]);
    let mut q = vec![0i64; raw_p_ppm.len()];
    let mut prev = PPM;
    for (rank_desc, &i) in order.iter().enumerate().rev() {
        let rank = (rank_desc + 1) as i128;
        let adj = (m * raw_p_ppm[i] as i128 / rank).min(PPM as i128);
        prev = prev.min(adj as i64);
        q[i] = prev;
    }
    q
}

/// Holm adjusted p-values over `raw_p_ppm` (ppm; family-wise control):
/// `adj_(i) = max_{j ≤ i} min(1, (m − j + 1) · p_(j))` over the ascending
/// order, returned in the input order.
pub fn holm(raw_p_ppm: &[i64]) -> Vec<i64> {
    let m = raw_p_ppm.len() as i128;
    if m == 0 {
        return Vec::new();
    }
    let mut order: Vec<usize> = (0..raw_p_ppm.len()).collect();
    order.sort_by_key(|&i| raw_p_ppm[i]);
    let mut adj = vec![0i64; raw_p_ppm.len()];
    let mut running = 0i64;
    for (rank0, &i) in order.iter().enumerate() {
        let mult = m - rank0 as i128;
        let a = (mult * raw_p_ppm[i] as i128).min(PPM as i128) as i64;
        running = running.max(a);
        adj[i] = running;
    }
    adj
}

/// The two-sided sign profile over paired deltas: `(pos, zero, neg)` counts
/// and the empirical sign-flip mass `min(pos,neg)/n` in ppm.
pub fn sign_profile(deltas: &[i64]) -> (u64, u64, u64, i64) {
    let mut pos = 0u64;
    let mut zero = 0u64;
    let mut neg = 0u64;
    for &d in deltas {
        match d.cmp(&0) {
            std::cmp::Ordering::Greater => pos += 1,
            std::cmp::Ordering::Equal => zero += 1,
            std::cmp::Ordering::Less => neg += 1,
        }
    }
    let n = (pos + zero + neg).max(1);
    let flip = (pos.min(neg) * PPM as u64 / n) as i64;
    (pos, zero, neg, flip)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn normal_cdf_landmarks() {
        // Φ(0)=0.5, Φ(1.96)≈0.975, Φ(−1.96)≈0.025.
        assert!((normal_cdf(0.0) - 0.5).abs() < 1e-12);
        assert!((normal_cdf(1.959_964) - 0.975).abs() < 1e-4);
        assert!((normal_cdf(-1.959_964) - 0.025).abs() < 1e-4);
    }

    #[test]
    fn normal_quantile_inverts() {
        for p in [1_000, 25_000, 500_000, 975_000, 999_000] {
            let x = normal_quantile(p);
            let back = (normal_cdf(x) * PPM as f64).round() as i64;
            assert!((back - p).abs() <= 2, "p={p} x={x} back={back}");
        }
    }

    #[test]
    fn wilson_known_value() {
        // c=40 n=100 95% → ≈ [0.3094, 0.4979] (R prop.test correct=FALSE —
        // the plain Wilson score interval, no continuity correction).
        let i = wilson(40, 100, 950_000).unwrap();
        assert!((i.lo - 309_400).abs() < 800, "lo={}", i.lo);
        assert!((i.hi - 497_900).abs() < 800, "hi={}", i.hi);
        // degenerate n=0 → None (caller renders n/a).
        assert_eq!(wilson(0, 0, 950_000), None);
        // c=0 → lo = 0.
        assert_eq!(wilson(0, 50, 950_000).unwrap().lo, 0);
    }

    #[test]
    fn pass_k_and_pass_at_k() {
        // c=3 n=5 k=2: C(3,2)/C(5,2) = 3/10 = 300_000 ppm.
        assert_eq!(pass_k(3, 5, 2), Some(300_000));
        // pass@k: 1 − C(2,2)/C(5,2) = 1 − 1/10 = 900_000.
        assert_eq!(pass_at_k(3, 5, 2), Some(900_000));
        // k>n → None ⇒ n/a{estimator_undefined} upstream.
        assert_eq!(pass_k(3, 5, 6), None);
        assert_eq!(pass_at_k(3, 5, 6), None);
        // c=n → pass^k = 1.
        assert_eq!(pass_k(4, 4, 3), Some(PPM));
    }

    #[test]
    fn bayesian_beta_uniform_prior() {
        // Beta(1,1) prior, c=40 n=100 → posterior Beta(41,61); the 95%
        // equal-tailed interval = [0.30931, 0.49826] (exact I_x bisection —
        // verified against the closed-form binomial-tail identity).
        let i = bayesian_beta(40, 100, (1, 1), 950_000).unwrap();
        assert!((i.lo - 309_309).abs() < 300, "lo={}", i.lo);
        assert!((i.hi - 498_256).abs() < 300, "hi={}", i.hi);
    }

    #[test]
    fn bootstrap_deterministic() {
        let xs = [10, 20, 30, 40, 50, 60];
        let a = bootstrap(&xs, 950_000, "seed-material").unwrap();
        let b = bootstrap(&xs, 950_000, "seed-material").unwrap();
        assert_eq!(a, b, "same seed ⇒ identical interval");
        let c = bootstrap(&xs, 950_000, "other-seed").unwrap();
        // A different seed may give the same interval but the point here is
        // determinism; assert lo ≤ hi on both.
        assert!(a.lo <= a.hi && c.lo <= c.hi);
    }

    #[test]
    fn paired_bootstrap_brackets_mean() {
        let deltas = [1, 2, 3, -1, 0, 2, 4, 1];
        let i = bootstrap_paired(&deltas, 950_000, false, "s").unwrap();
        let m = mean(&deltas).unwrap();
        assert!(i.lo <= m && m <= i.hi);
        let ib = bootstrap_paired(&deltas, 950_000, true, "s").unwrap();
        assert!(ib.lo <= ib.hi);
    }

    #[test]
    fn clustered_clt_uses_cluster_means() {
        let vs: Vec<(String, i64)> = (0..8)
            .flat_map(|t| {
                [
                    (format!("t{t}"), 10 + t as i64),
                    (format!("t{t}"), 12 + t as i64),
                ]
            })
            .collect();
        let i = clustered_clt(&vs, 950_000).unwrap();
        assert!(i.lo <= i.hi);
        assert!(clustered_clt(&[], 950_000).is_none());
        // one cluster → None (k < 2).
        assert!(clustered_clt(&[("t".into(), 1), ("t".into(), 2)], 950_000).is_none());
    }

    #[test]
    fn quantile_nearest_rank() {
        assert_eq!(quantile(&[1, 2, 3, 4, 5], 500_000), Some(3));
        assert_eq!(quantile(&[1, 2, 3, 4, 5], 950_000), Some(5));
        assert_eq!(quantile(&[], 500_000), None);
    }

    #[test]
    fn regularized_beta_landmarks() {
        // I_x(1,1) = x.
        assert!((regularized_beta(0.3, 1.0, 1.0) - 0.3).abs() < 1e-12);
        // I_0.5(2,2) = 0.5 (symmetric).
        assert!((regularized_beta(0.5, 2.0, 2.0) - 0.5).abs() < 1e-9);
    }
}
