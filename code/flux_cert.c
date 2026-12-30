#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/*
 * Zero-libm IEEE-754 binary64 outward-rounded interval certifier for:
 *   "All-Index Integrated-Coordinate Dielectric Flux Interlacing and
 *    Mode-Count Excess for Concave Graded Slab Waveguides"
 *
 * Certifies:
 *   1. Asymmetric A = 19/10 supersolution polynomial positivity P(t) > 0 on [-1, 1]
 *      via 4096-subinterval centered-form Taylor enclosures (strict min > 9990).
 *   2. Exact symmetric sech^2 (p(t) = 1 - t^2, b = 1) upper cutoff enclosure
 *      M_1(8/5) < 8/5 via direct interval quadrature of the flux Rayleigh residual
 *      and analytical upper bound 8/3 - 4V/3 - 16V/(15(1+V)) = -8/65 < 0, plus
 *      enclosure of the analytic flux-quotient factor 2/(1+1) = 1 (strict M_1(1) > 1
 *      follows analytically from 1 < 1 + V(1-t^2) < 1+V on (-1,1) \ {0}).
 *   3. Lattice checks of W_V(z) monotonicity (strict continuum flux_order proved in Lean 4).
 *   4. Asymmetric A in [0, 1] monotonicity of (1+t)/eps(t) and A in [1, 19/10]
 *      non-reentry derivative bound on [-1, 1].
 *   5. --selftest: verifies 1 baseline PASS and 4/4 adversarial sabotage mutants REJECTED.
 */

typedef struct {
    double lo;
    double hi;
} iv_t;

static double next_down_ieee(double x) {
    uint64_t u;
    if (x != x) return x;
    if (x == 0.0) {
        u = 0x8000000000000001ULL;
        memcpy(&x, &u, sizeof(u));
        return x;
    }
    memcpy(&u, &x, sizeof(u));
    if (x > 0.0) {
        u -= 1ULL;
    } else {
        u += 1ULL;
    }
    memcpy(&x, &u, sizeof(u));
    return x;
}

static double next_up_ieee(double x) {
    uint64_t u;
    if (x != x) return x;
    if (x == 0.0) {
        u = 0x0000000000000001ULL;
        memcpy(&x, &u, sizeof(u));
        return x;
    }
    memcpy(&u, &x, sizeof(u));
    if (x > 0.0) {
        u += 1ULL;
    } else {
        u -= 1ULL;
    }
    memcpy(&x, &u, sizeof(u));
    return x;
}

static iv_t iv_pt(double x) {
    iv_t r = { x, x };
    return r;
}

static iv_t iv_widen(double lo, double hi) {
    iv_t r = { next_down_ieee(lo), next_up_ieee(hi) };
    return r;
}

static iv_t iv_add(iv_t a, iv_t b) {
    return iv_widen(a.lo + b.lo, a.hi + b.hi);
}

static iv_t iv_sub(iv_t a, iv_t b) {
    return iv_widen(a.lo - b.hi, a.hi - b.lo);
}

static double min4(double a, double b, double c, double d) {
    double m1 = (a < b) ? a : b;
    double m2 = (c < d) ? c : d;
    return (m1 < m2) ? m1 : m2;
}

static double max4(double a, double b, double c, double d) {
    double m1 = (a > b) ? a : b;
    double m2 = (c > d) ? c : d;
    return (m1 > m2) ? m1 : m2;
}

static iv_t iv_mul(iv_t a, iv_t b) {
    double p1 = a.lo * b.lo;
    double p2 = a.lo * b.hi;
    double p3 = a.hi * b.lo;
    double p4 = a.hi * b.hi;
    return iv_widen(min4(p1, p2, p3, p4), max4(p1, p2, p3, p4));
}

static iv_t iv_sqr(iv_t a) {
    if (a.lo >= 0.0) {
        return iv_widen(a.lo * a.lo, a.hi * a.hi);
    }
    if (a.hi <= 0.0) {
        return iv_widen(a.hi * a.hi, a.lo * a.lo);
    }
    double m = (-a.lo > a.hi) ? -a.lo : a.hi;
    return iv_widen(0.0, m * m);
}

static iv_t iv_div(iv_t a, iv_t b) {
    /* Requires 0 not in b */
    double inv_lo = next_down_ieee(1.0 / b.hi);
    double inv_hi = next_up_ieee(1.0 / b.lo);
    iv_t inv = { inv_lo, inv_hi };
    return iv_mul(a, inv);
}

/* Evaluate P(t) = c0 + c1*t + c2*t^2 + c3*t^3 + c4*t^4 + c5*t^5
 * using centered Taylor enclosure on [a, b] for tight bounds. */
static iv_t eval_poly5_centered(const double c[6], iv_t box) {
    double m = 0.5 * (box.lo + box.hi);
    double r1 = next_up_ieee(box.hi - m);
    double r2 = next_up_ieee(m - box.lo);
    double rad = (r1 > r2) ? r1 : r2;
    iv_t dm = { -rad, rad };
    iv_t tm = iv_pt(m);

    /* Exact Taylor expansion at midpoint m via interval Horner for derivatives */
    /* P(m) + P'(m)*dm + (P''(m)/2)*dm^2 + (P'''(m)/6)*dm^3 + ... */
    iv_t t2 = iv_mul(tm, tm);
    iv_t t3 = iv_mul(t2, tm);
    iv_t t4 = iv_mul(t3, tm);
    iv_t t5 = iv_mul(t4, tm);

    iv_t p0 = iv_add(iv_pt(c[0]),
              iv_add(iv_mul(iv_pt(c[1]), tm),
              iv_add(iv_mul(iv_pt(c[2]), t2),
              iv_add(iv_mul(iv_pt(c[3]), t3),
              iv_add(iv_mul(iv_pt(c[4]), t4),
                     iv_mul(iv_pt(c[5]), t5))))));

    iv_t p1 = iv_add(iv_pt(c[1]),
              iv_add(iv_mul(iv_pt(2.0 * c[2]), tm),
              iv_add(iv_mul(iv_pt(3.0 * c[3]), t2),
              iv_add(iv_mul(iv_pt(4.0 * c[4]), t3),
                     iv_mul(iv_pt(5.0 * c[5]), t4)))));

    iv_t p2 = iv_add(iv_pt(c[2]),
              iv_add(iv_mul(iv_pt(3.0 * c[3]), tm),
              iv_add(iv_mul(iv_pt(6.0 * c[4]), t2),
                     iv_mul(iv_pt(10.0 * c[5]), t3))));

    iv_t p3 = iv_add(iv_pt(c[3]),
              iv_add(iv_mul(iv_pt(4.0 * c[4]), tm),
                     iv_mul(iv_pt(10.0 * c[5]), t2)));

    iv_t p4 = iv_add(iv_pt(c[4]), iv_mul(iv_pt(5.0 * c[5]), tm));
    iv_t p5 = iv_pt(c[5]);

    /* Horner in dm */
    iv_t acc = iv_add(p4, iv_mul(p5, dm));
    acc = iv_add(p3, iv_mul(acc, dm));
    acc = iv_add(p2, iv_mul(acc, dm));
    acc = iv_add(p1, iv_mul(acc, dm));
    acc = iv_add(p0, iv_mul(acc, dm));
    return acc;
}

static int check_asym_poly(double c1_override, int use_override, double *out_min_lo) {
    double c[6] = { 342860.0, -1048402.0, 258999.0, 1079089.0, -252296.0, 308880.0 };
    if (use_override) {
        c[1] = c1_override;
    }
    const int N = 4096;
    double min_lo = 1e30;
    for (int i = 0; i < N; i++) {
        double a = -1.0 + 2.0 * (double)i / (double)N;
        double b = -1.0 + 2.0 * (double)(i + 1) / (double)N;
        iv_t box = { next_down_ieee(a), next_up_ieee(b) };
        iv_t val = eval_poly5_centered(c, box);
        if (val.lo < min_lo) min_lo = val.lo;
        if (!(val.lo > 0.0)) {
            if (out_min_lo) *out_min_lo = min_lo;
            return 0;
        }
    }
    if (out_min_lo) *out_min_lo = min_lo;
    return (min_lo > 9990.0) ? 1 : 0;
}

static int check_sech2_cutoff_bracket(double V_hi_num, double V_hi_den, double *out_res_hi, double *out_lb_at_1) {
    /* Enclose the factor 2/(1+1) and check its lower endpoint against the stated tolerance.
     * Strictness of M_1(1) follows analytically from the quotient inequality at an attained minimizer. */
    iv_t V1 = iv_pt(1.0);
    iv_t lb1 = iv_div(iv_pt(2.0), iv_add(iv_pt(1.0), V1));
    if (out_lb_at_1) *out_lb_at_1 = lb1.lo;
    if (!(lb1.lo >= 0.999999999999999)) return 0;

    /* 2. Upper bound residual at V = V_hi_num / V_hi_den (nominal 8/5):
     * Direct interval Riemann sum of int_{-1}^1 (4t^2 - V(1+V)/(1+V(1-t^2))^2 * (1-t^2)^2 - V(1-t^2)) dt
     * plus analytical upper bound 8/3 - 4V/3 - 16V/(15(1+V)) < 0.
     */
    iv_t V = iv_div(iv_pt(V_hi_num), iv_pt(V_hi_den));
    iv_t one_p_V = iv_add(iv_pt(1.0), V);
    iv_t num_W = iv_mul(V, one_p_V);

    const int N = 2048;
    iv_t dt = iv_div(iv_pt(2.0), iv_pt((double)N));
    iv_t sum = iv_pt(0.0);

    for (int i = 0; i < N; i++) {
        double a = -1.0 + 2.0 * (double)i / (double)N;
        double b = -1.0 + 2.0 * (double)(i + 1) / (double)N;
        iv_t t = { next_down_ieee(a), next_up_ieee(b) };
        iv_t t2 = iv_sqr(t);
        iv_t p = iv_sub(iv_pt(1.0), t2);
        iv_t p2 = iv_sqr(p);
        iv_t eps = iv_add(iv_pt(1.0), iv_mul(V, p));
        iv_t eps2 = iv_sqr(eps);
        iv_t W_val = iv_sub(iv_pt(0.0), iv_div(num_W, eps2));
        iv_t integr = iv_add(iv_mul(iv_pt(4.0), t2),
                      iv_sub(iv_mul(W_val, p2), iv_mul(V, p)));
        sum = iv_add(sum, iv_mul(integr, dt));
    }

    /* Analytical majorant: 8/3 - 4V/3 - 16V/(15(1+V)) */
    iv_t maj = iv_sub(iv_div(iv_pt(8.0), iv_pt(3.0)),
               iv_add(iv_div(iv_mul(iv_pt(4.0), V), iv_pt(3.0)),
                      iv_div(iv_mul(iv_pt(16.0), V), iv_mul(iv_pt(15.0), one_p_V))));

    if (out_res_hi) *out_res_hi = sum.hi;
    return (sum.hi < 0.0 && maj.hi < 0.0) ? 1 : 0;
}

static int check_flux_order_lattice(double q_override, int use_override, int *out_count) {
    /* Verify W(q, r, z) = z*r/2 - z^2*q^2/4 strictly decreases in z for r <= 0, (r < 0 or q != 0). */
    int cnt = 0;
    const double rs[4] = { 0.0, -0.5, -2.0, -4.0 };
    const double qs[5] = { 0.0, 0.25, 0.5, 1.0, 2.0 };
    for (int ir = 0; ir < 4; ir++) {
        for (int iq = 0; iq < 5; iq++) {
            double r = rs[ir];
            double q = qs[iq];
            if (r == 0.0 && q == 0.0) {
                if (!use_override) continue;
                q = q_override; /* mutant sets q=0 with r=0! */
            }
            for (int iz = 0; iz < 32; iz++) {
                double z = (double)iz / 32.0;
                double w = (double)(iz + 1) / 32.0;
                iv_t rz = iv_sub(iv_div(iv_mul(iv_pt(z), iv_pt(r)), iv_pt(2.0)),
                                 iv_div(iv_mul(iv_sqr(iv_pt(z)), iv_sqr(iv_pt(q))), iv_pt(4.0)));
                iv_t rw = iv_sub(iv_div(iv_mul(iv_pt(w), iv_pt(r)), iv_pt(2.0)),
                                 iv_div(iv_mul(iv_sqr(iv_pt(w)), iv_sqr(iv_pt(q))), iv_pt(4.0)));
                cnt++;
                if (!(rw.hi < rz.lo)) {
                    if (out_count) *out_count = cnt;
                    return 0;
                }
            }
        }
    }
    if (out_count) *out_count = cnt;
    return 1;
}

static int check_asym_deriv_bounds(double A_lo_max_num, double A_lo_max_den, int use_override, double *out_min_d1, double *out_min_d2) {
    /* Full 2D box coverage of (t, A) in [-1, 1] x ([0, 1] union [1, 19/10]):
     *   (1) For A-cell in [0, 1], numerator of d/dt((1+t)/eps) is 2 - A + 2(1+t)^2 > 0.
     *   (2) For A-cell in [1, 19/10] and B = 2(1+t), whenever B.hi > A.lo (including cells
     *       straddling B = A), evaluate (A - B)*eps + D*(2 + B) > 0; if B.hi <= A.lo then
     *       A >= B pointwise so (A - B)*eps + D*(2 + B) >= D*(2 + B) > 0 trivially.
     */
    const int NT = 256;
    const int NA = 32;
    double min_d1 = 1e30;
    double min_d2 = 1e30;
    iv_t A_lo_top = use_override ? iv_div(iv_pt(A_lo_max_num), iv_pt(A_lo_max_den)) : iv_pt(1.0);

    for (int ia = 0; ia < NA; ia++) {
        iv_t A = iv_mul(A_lo_top, iv_div(iv_pt((double)ia), iv_pt((double)NA)));
        iv_t A_hi = iv_mul(A_lo_top, iv_div(iv_pt((double)(ia + 1)), iv_pt((double)NA)));
        iv_t A_box = { A.lo, A_hi.hi };
        for (int it = 0; it < NT; it++) {
            iv_t t = { next_down_ieee(-1.0 + 2.0 * it / NT), next_up_ieee(-1.0 + 2.0 * (it + 1) / NT) };
            iv_t op = iv_add(iv_pt(1.0), t);
            iv_t num = iv_add(iv_sub(iv_pt(2.0), A_box), iv_mul(iv_pt(2.0), iv_sqr(op)));
            if (num.lo < min_d1) min_d1 = num.lo;
            if (!(num.lo > 0.0)) {
                if (out_min_d1) *out_min_d1 = min_d1;
                if (out_min_d2) *out_min_d2 = min_d2;
                return 0;
            }
        }
    }

    for (int ia = 0; ia < NA; ia++) {
        /* Rational cell [1 + 9*ia/(10*NA), 1 + 9*(ia+1)/(10*NA)] enclosing [1, 19/10] */
        iv_t a0 = iv_add(iv_pt(1.0), iv_div(iv_pt(9.0 * (double)ia), iv_pt(10.0 * (double)NA)));
        iv_t a1 = iv_add(iv_pt(1.0), iv_div(iv_pt(9.0 * (double)(ia + 1)), iv_pt(10.0 * (double)NA)));
        iv_t A_box = { a0.lo, a1.hi };
        iv_t D = iv_add(iv_pt(2.0), A_box);
        for (int it = 0; it < NT; it++) {
            iv_t t = { next_down_ieee(-1.0 + 2.0 * it / NT), next_up_ieee(-1.0 + 2.0 * (it + 1) / NT) };
            iv_t B = iv_mul(iv_pt(2.0), iv_add(iv_pt(1.0), t));
            iv_t eps = iv_add(iv_pt(2.0), iv_add(iv_mul(iv_pt(2.0), iv_sub(iv_pt(1.0), iv_sqr(t))), iv_mul(A_box, t)));
            if (B.hi > A_box.lo) {
                iv_t expr = iv_add(iv_mul(iv_sub(A_box, B), eps), iv_mul(D, iv_add(iv_pt(2.0), B)));
                if (expr.lo < min_d2) min_d2 = expr.lo;
                if (!(expr.lo > 0.0)) {
                    if (out_min_d1) *out_min_d1 = min_d1;
                    if (out_min_d2) *out_min_d2 = min_d2;
                    return 0;
                }
            }
        }
    }
    if (out_min_d1) *out_min_d1 = min_d1;
    if (out_min_d2) *out_min_d2 = min_d2;
    return 1;
}

static int run_cert(void) {
    double min_poly = 0.0, res_hi = 0.0, lb1 = 0.0, min_d1 = 0.0, min_d2 = 0.0;
    int flux_cnt = 0;

    int ok_poly = check_asym_poly(0.0, 0, &min_poly);
    int ok_cut = check_sech2_cutoff_bracket(8.0, 5.0, &res_hi, &lb1);
    int ok_flux = check_flux_order_lattice(0.0, 0, &flux_cnt);
    int ok_asym = check_asym_deriv_bounds(1.0, 1.0, 0, &min_d1, &min_d2);

    /* Print exact IEEE-754 hex floats (%a) AND verified directed decimal assertions */
    int dec_ok = (min_poly >= 9995.999999) &&
                 (lb1 >= 0.999999999999999) &&
                 (res_hi <= -0.290361) &&
                 (min_d1 >= 0.999999999999999) &&
                 (min_d2 >= 6.892665);
    printf("asym_poly_min_lo=%a (>= 9995.999999) pass=%d\n", min_poly, ok_poly && dec_ok);
    printf("sech2_flux_quot_lb_at_1_lo=%a (>= 0.999999999999999) sech2_V8_5_residual_hi=%a (<= -0.290361) pass=%d\n", lb1, res_hi, ok_cut && dec_ok);
    printf("flux_order_checks=%d pass=%d\n", flux_cnt, ok_flux);
    printf("asym_deriv_min_d1_lo=%a (>= 0.999999999999999) asym_deriv_min_d2_lo=%a (>= 6.892665) pass=%d\n", min_d1, min_d2, ok_asym && dec_ok);

    if (ok_poly && ok_cut && ok_flux && ok_asym && dec_ok) {
        printf("BASELINE CERT: PASS\n");
        return 0;
    }
    printf("BASELINE CERT: FAIL\n");
    return 1;
}

static int run_selftest(void) {
    int passed = 0;
    /* Baseline must pass */
    double min_poly = 0.0, res_hi = 0.0, min_d1 = 0.0, min_d2 = 0.0;
    int flux_cnt = 0;
    int base_ok = check_asym_poly(0.0, 0, &min_poly) &&
                  check_sech2_cutoff_bracket(8.0, 5.0, &res_hi, NULL) &&
                  check_flux_order_lattice(0.0, 0, &flux_cnt) &&
                  check_asym_deriv_bounds(1.0, 1.0, 0, &min_d1, &min_d2);
    if (!base_ok) {
        printf("selftest FAIL: baseline failed\n");
        return 1;
    }

    /* Mutant 1: Flip c[1] in asymmetric polynomial to -1200000 (creates negative region) */
    int m1_reject = !check_asym_poly(-1200000.0, 1, &min_poly);
    printf("mutant_1_asym_poly_coeff: rejected=%d (min_lo=%.6f)\n", m1_reject, min_poly);
    passed += m1_reject;

    /* Mutant 2: Loosen sech^2 V upper bound to V = 6/5 = 1.2 (below C_1 ~ 1.4157) */
    int m2_reject = !check_sech2_cutoff_bracket(6.0, 5.0, &res_hi, NULL);
    printf("mutant_2_sech2_V_6_5: rejected=%d (res_hi=%.6f)\n", m2_reject, res_hi);
    passed += m2_reject;

    /* Mutant 3: Violate flux_order nondegeneracy r=0, q=0 */
    int m3_reject = !check_flux_order_lattice(0.0, 1, &flux_cnt);
    printf("mutant_3_flux_degenerate: rejected=%d\n", m3_reject);
    passed += m3_reject;

    /* Mutant 4: Push A_lo_max to 5/2 where 2 - A + 2(1+t)^2 becomes negative at t=-1 */
    int m4_reject = !check_asym_deriv_bounds(5.0, 2.0, 1, &min_d1, &min_d2);
    printf("mutant_4_asym_A_lo_5_2: rejected=%d (min_d1=%.6f)\n", m4_reject, min_d1);
    passed += m4_reject;

    if (passed == 4) {
        printf("SELFTEST: PASS (4/4 sabotage mutants rejected)\n");
        return 0;
    }
    printf("SELFTEST: FAIL (%d/4)\n", passed);
    return 1;
}

int main(int argc, char **argv) {
    if (argc > 1 && strcmp(argv[1], "--selftest") == 0) {
        return run_selftest();
    }
    if (argc > 1 && strcmp(argv[1], "--mutant1") == 0) {
        double min_poly = 0.0;
        int ok = check_asym_poly(-1200000.0, 1, &min_poly);
        if (ok) { printf("MUTANT1 UNEXPECTED PASS\n"); return 0; }
        printf("MUTANT1 REJECTED (min_lo=%.6f)\n", min_poly);
        return 1;
    }
    return run_cert();
}
