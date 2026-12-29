"""Exact algebra under the Lipschitz lemma for the exit margin, node S2 of LEAF_B.md.

Joins by reading, not checked here (all are in s2-exit-margin-lipschitz.md):
- Scalar identities stand for vector ones: |r x v|^2 + (r.v)^2 = |r|^2 |v|^2 is the Lagrange
  identity, shown below in the plane (components) and read for space.
- The definition of the margin vector (what A(x) asks of R) is not in the repo; see the md.
No source was used. Whittaker and Szebehely were not read.

The former `sorry` (gradient of E_pair and of |r x v|^2, then the mean value inequality) is
closed below by a direct difference bound instead: totum's `mean_value` refuses a non-polynomial
function (`E_pair` has `k/|r|`, `|r x v|^2` has no root but its claimed Lipschitz constant is not
plain either), confirmed blocking in
`s2-exit-margin-lipschitz.feature-retry.review.md`. The replacement bounds `|F(x) - F(c)|`
directly, by Cauchy-Schwarz on the difference, with no derivative and no `mean_value` call. Same
technique, independently proved for problemsoflife.xyz `c-3ad573fc9942`
(github.com/tinyhumansai/totum issue #852): `energy_bound.totum.py`'s `energy_abs_bound` and
`spin_bound.totum.py`'s `spin_abs_bound`, ported here to this leaf's pair-state variables (no
Jacobi `z`/row reduction needed: this leaf already works at the single-pair `(r, v)` level).
"""

from fractions import Fraction

from totum import *

ma, mb, mi, mj, mk = [unknown(s) for s in ("ma", "mb", "mi", "mj", "mk")]
r1, r2, v1, v2, x, y, s, t = [unknown(z) for z in ("r1", "r2", "v1", "v2", "x", "y", "s", "t")]
jc, jx, L, w = [unknown(z) for z in ("jc", "jx", "L", "w")]
r3, v3 = [unknown(z) for z in ("r3", "v3")]

kap = mi + mj
kapp = mi + mk
M = mi + mj + mk


@theorem
def the_pair_floor_has_the_inverse_total_mass():
    # n_ab / k_ab = 1 / (m_a + m_b) with n = ma mb / (ma + mb), k = ma mb (G = 1).
    with given(ma > 0, mb > 0):
        n = ma * mb / (ma + mb)
        k = ma * mb
        return show(n / k == 1 / (ma + mb))


@theorem
def lagrange_identity_in_the_plane():
    return show(
        (r1 * v2 - r2 * v1) ** 2 + (r1 * v1 + r2 * v2) ** 2 == (r1**2 + r2**2) * (v1**2 + v2**2)
    )


@theorem
def cauchy_schwarz_for_two_terms():
    # (x s + y t)^2 + (x t - y s)^2 == (x^2 + y^2)(s^2 + t^2): the step |dr||v| + |r||dv|.
    return show((x * s + y * t) ** 2 + (x * t - y * s) ** 2 == (x**2 + y**2) * (s**2 + t**2))


@theorem
def the_two_weights_on_q_add_to_one():
    with given(mi > 0, mj > 0):
        return show(mj / kap + mi / kap == 1)


@theorem
def every_row_of_the_change_has_norm_squared_at_most_two():
    # rows: (1, 0), (a, 1), (-a2, 1) for the three gaps; (b, -c) for R' = |Y'|.
    with given(mi > 0, mj > 0, mk > 0):
        a, a2 = mj / kap, mi / kap
        b, c = mi * M / (kap * kapp), mk / kapp
        return (
            show(1 + a * a <= 2)
            and show(1 + a2 * a2 <= 2)
            and show(b * b + c * c <= 2)
            and show(b * b + c * c < 2)
            and show(b <= 1)
        )


@theorem
def b_is_at_most_one_because_the_product_has_a_spare_term():
    # kappa kappa' - m_i M = m_j m_k >= 0
    with given(mi > 0, mj > 0, mk > 0):
        return show(kap * kapp - mi * M == mj * mk) and show(mj * mk > 0)


@theorem
def one_pair_kinetic_energy_is_at_most_all_of_it():
    # 2T = n u^2 + f V^2 with f > 0 gives n u^2 <= 2T; the same for the primed pair by the metric
    # identity of s2-jacobi-change-map.
    with given(mi > 0, mj > 0, mk > 0):
        n, f = mi * mj / kap, kap * mk / M
        u, V = unknown("u"), unknown("V")
        return show(n * u * u <= n * u * u + f * V * V)


@theorem
def a_margin_at_the_centre_beyond_the_loss_is_a_margin_at_every_point():
    # |j(x) - j(c)| <= L w, j(c) > L w  =>  j(x) > 0.
    with given(jc > L * w, jx >= jc - L * w, L >= 0, w >= 0):
        return show(jx > 0)


# =============================================================================================
# Direct difference bounds for E_pair and |r x v|^2, replacing the gradient + mean value route.
# Ported from the independently proved c-3ad573fc9942 (problemsoflife.xyz), same technique, this
# leaf's own pair-state variables: the primed point (rc1, rc2, rc3, vc1, vc2, vc3) is the pair's
# position and velocity at the other end of the chord; (r1, r2, r3, v1, v2, v3) above is the first
# end. No Jacobi z or row reduction: this leaf already takes r, v as the state.
# =============================================================================================

# --- generic lemmas ---

a_cs, b_cs, p_cs, q_cs = unknown("a_cs"), unknown("b_cs"), unknown("p_cs"), unknown("q_cs")


@theorem
def cauchy_schwarz_2d():
    return show(a_cs * p_cs + b_cs * q_cs <= sqrt(a_cs**2 + b_cs**2) * sqrt(p_cs**2 + q_cs**2))


Cm, Pm, Qm = unknown("Cm"), unknown("Pm"), unknown("Qm")


@theorem
def mul_nonneg():
    with given(Cm >= 0, Pm <= Qm):
        return show(Cm * Pm <= Cm * Qm)


Asm, Bsm = unknown("Asm"), unknown("Bsm")


@theorem
def sq_monotonic():
    """0 <= A <= B => A^2 <= B^2."""
    with given(Asm >= 0, Asm <= Bsm):
        return show(Asm**2 <= Bsm**2)


Px, Py, Pz, Qx, Qy, Qz = (
    unknown("Px"),
    unknown("Py"),
    unknown("Pz"),
    unknown("Qx"),
    unknown("Qy"),
    unknown("Qz"),
)


@theorem
def cauchy_schwarz_3d():
    return show(
        Px * Qx + Py * Qy + Pz * Qz <= sqrt(Px**2 + Py**2 + Pz**2) * sqrt(Qx**2 + Qy**2 + Qz**2)
    )


@theorem
def triangle_3d():
    return show(
        sqrt((Px + Qx) ** 2 + (Py + Qy) ** 2 + (Pz + Qz) ** 2)
        <= sqrt(Px**2 + Py**2 + Pz**2) + sqrt(Qx**2 + Qy**2 + Qz**2)
    )


@theorem
def reverse_triangle_3d():
    return show(
        sqrt((Px + Qx) ** 2 + (Py + Qy) ** 2 + (Pz + Qz) ** 2)
        >= sqrt(Px**2 + Py**2 + Pz**2) - sqrt(Qx**2 + Qy**2 + Qz**2)
    )


ax, ay, az, bx, by, bz = (
    unknown("ax"),
    unknown("ay"),
    unknown("az"),
    unknown("bx"),
    unknown("by"),
    unknown("bz"),
)


@theorem
def cross_product_bound_squared():
    cx, cy, cz = ay * bz - az * by, az * bx - ax * bz, ax * by - ay * bx
    return show(cx**2 + cy**2 + cz**2 <= (ax**2 + ay**2 + az**2) * (bx**2 + by**2 + bz**2))


@theorem
def cross_product_bound():
    cx, cy, cz = ay * bz - az * by, az * bx - ax * bz, ax * by - ay * bx
    norm_a = sqrt(ax**2 + ay**2 + az**2)
    norm_b = sqrt(bx**2 + by**2 + bz**2)
    return show(sqrt(cx**2 + cy**2 + cz**2) <= norm_a * norm_b, using=[cross_product_bound_squared])


def _cross(ax_, ay_, az_, bx_, by_, bz_):
    return ay_ * bz_ - az_ * by_, az_ * bx_ - ax_ * bz_, ax_ * by_ - ay_ * bx_


# --- the pair state, its chord partner, and the box hypotheses ---

rc1, rc2, rc3, vc1, vc2, vc3 = [unknown(z) for z in ("rc1", "rc2", "rc3", "vc1", "vc2", "vc3")]
nred, kprod, d_ab, Dl_ab, Vb_ab = (
    unknown("nred"),
    unknown("kprod"),
    unknown("d_ab"),
    unknown("Dl_ab"),
    unknown("Vb_ab"),
)

gap_r = sqrt(r1**2 + r2**2 + r3**2)
gap_rp = sqrt(rc1**2 + rc2**2 + rc3**2)
dr2 = (r1 - rc1) ** 2 + (r2 - rc2) ** 2 + (r3 - rc3) ** 2
dv2 = (v1 - vc1) ** 2 + (v2 - vc2) ** 2 + (v3 - vc3) ** 2

EXIT_GIVEN = [
    nred > 0,
    kprod > 0,
    d_ab > 0,
    Dl_ab >= d_ab,
    Vb_ab >= 0,
    gap_r >= d_ab,
    gap_rp >= d_ab,
    gap_r <= Dl_ab,
    gap_rp <= Dl_ab,
    v1**2 + v2**2 + v3**2 <= Vb_ab**2,
    vc1**2 + vc2**2 + vc3**2 <= Vb_ab**2,
]
EXIT_EXAMPLE = [
    nred == 1,
    kprod == 1,
    d_ab == 1,
    Dl_ab == 4,
    Vb_ab == 2,
    r1 == 1,
    r2 == 0,
    r3 == 0,
    v1 == 0,
    v2 == 1,
    v3 == 0,
    rc1 == 1,
    rc2 == 0,
    rc3 == Fraction(1, 10),
    vc1 == 0,
    vc2 == 1,
    vc3 == 0,
]
POS_EXAMPLE_EXIT = [
    nred == 1,
    kprod == 1,
    d_ab == 1,
    Dl_ab == 4,
    Vb_ab == 2,
    r1 == 1,
    r2 == 0,
    r3 == Fraction(1, 10),
    v1 == 0,
    v2 == 1,
    v3 == 0,
    rc1 == 1,
    rc2 == 0,
    rc3 == 0,
    vc1 == 0,
    vc2 == 1,
    vc3 == 0,
]

# The floor/spin half only ever needs the upper gap bound (Dl_ab) and the velocity bound: no
# d_ab, nred or kprod. A separate, leaner given-set here (matching the independently checked
# spin_bound.totum.py's SPIN_GIVEN exactly) keeps the example-satisfiability check to the same
# shape that already verifies, rather than asking it to witness the energy hypotheses too.
FLOOR_GIVEN = [
    Dl_ab >= 0,
    Vb_ab >= 0,
    r1**2 + r2**2 + r3**2 <= Dl_ab**2,
    rc1**2 + rc2**2 + rc3**2 <= Dl_ab**2,
    v1**2 + v2**2 + v3**2 <= Vb_ab**2,
    vc1**2 + vc2**2 + vc3**2 <= Vb_ab**2,
]
FLOOR_EXAMPLE = [
    Dl_ab == 2,
    Vb_ab == 2,
    r1 == 1,
    r2 == 0,
    r3 == 0,
    v1 == 0,
    v2 == 1,
    v3 == 0,
    rc1 == 1,
    rc2 == 0,
    rc3 == Fraction(1, 10),
    vc1 == 0,
    vc2 == 1,
    vc3 == 0,
]
FLOOR_POS_EXAMPLE = [
    Dl_ab == 2,
    Vb_ab == 2,
    r1 == 1,
    r2 == 0,
    r3 == Fraction(1, 10),
    v1 == 0,
    v2 == 1,
    v3 == 0,
    rc1 == 1,
    rc2 == 0,
    rc3 == 0,
    vc1 == 0,
    vc2 == 1,
    vc3 == 0,
]


# --- E_pair = nred/2 |v|^2 - kprod/|r| is Lipschitz in (r, v) with constant
#     sqrt(nred^2 Vb_ab^2 + kprod^2/d_ab^4) ---


@theorem
def kinetic_term_bound_pair():
    """|v|^2 - |v'|^2 <= 2 Vb_ab sqrt(dv2)."""
    with given(*EXIT_GIVEN, example=EXIT_EXAMPLE):
        cs = cauchy_schwarz_3d.where(
            [
                (Px, v1 - vc1),
                (Py, v2 - vc2),
                (Pz, v3 - vc3),
                (Qx, v1 + vc1),
                (Qy, v2 + vc2),
                (Qz, v3 + vc3),
            ]
        )
        tri = triangle_3d.where([(Px, v1), (Py, v2), (Pz, v3), (Qx, vc1), (Qy, vc2), (Qz, vc3)])
        ident = (v1 - vc1) * (v1 + vc1) + (v2 - vc2) * (v2 + vc2) + (v3 - vc3) * (
            v3 + vc3
        ) == v1**2 + v2**2 + v3**2 - (vc1**2 + vc2**2 + vc3**2)
        show(ident)
        v_mag = sqrt(v1**2 + v2**2 + v3**2) <= Vb_ab
        show(v_mag, using=[Vb_ab])
        vc_mag = sqrt(vc1**2 + vc2**2 + vc3**2) <= Vb_ab
        show(vc_mag, using=[Vb_ab])
        return show(
            v1**2 + v2**2 + v3**2 - (vc1**2 + vc2**2 + vc3**2) <= 2 * Vb_ab * sqrt(dv2),
            using=[cs, tri, ident, v_mag, vc_mag],
        )


@theorem
def potential_term_bound_pair():
    """1/gap_r - 1/gap_rp <= sqrt(dr2) / d_ab^2."""
    with given(*EXIT_GIVEN, example=EXIT_EXAMPLE):
        rev = reverse_triangle_3d.where(
            [(Px, rc1), (Py, rc2), (Pz, rc3), (Qx, r1 - rc1), (Qy, r2 - rc2), (Qz, r3 - rc3)]
        )
        return show(1 / gap_r - 1 / gap_rp <= sqrt(dr2) / d_ab**2, using=[rev, d_ab, gap_r, gap_rp])


@theorem
def naive_energy_bound_pair():
    with given(*EXIT_GIVEN, example=EXIT_EXAMPLE):
        kin = kinetic_term_bound_pair
        pot_swap = potential_term_bound_pair.where(
            [(r1, rc1), (r2, rc2), (r3, rc3), (rc1, r1), (rc2, r2), (rc3, r3)]
        )
        return show(
            nred / 2 * (v1**2 + v2**2 + v3**2 - (vc1**2 + vc2**2 + vc3**2))
            - kprod * (1 / gap_r - 1 / gap_rp)
            <= nred * Vb_ab * sqrt(dv2) + kprod / d_ab**2 * sqrt(dr2),
            using=[kin, pot_swap],
        )


@theorem
def cs_energy_bound_pair():
    with given(*EXIT_GIVEN, example=EXIT_EXAMPLE):
        cs = cauchy_schwarz_2d.where(
            [(a_cs, nred * Vb_ab), (b_cs, kprod / d_ab**2), (p_cs, sqrt(dv2)), (q_cs, sqrt(dr2))]
        )
        return show(
            nred * Vb_ab * sqrt(dv2) + kprod / d_ab**2 * sqrt(dr2)
            <= sqrt(nred**2 * Vb_ab**2 + kprod**2 / d_ab**4) * sqrt(dv2 + dr2),
            using=[cs],
        )


@theorem
def energy_diff_bound_pair():
    """nred/2 (|v|^2-|v'|^2) - kprod(1/gap_r - 1/gap_rp)
    <= sqrt(nred^2 Vb_ab^2 + kprod^2/d_ab^4) sqrt(dv2+dr2)."""
    with given(*EXIT_GIVEN, example=EXIT_EXAMPLE):
        return show(
            nred / 2 * (v1**2 + v2**2 + v3**2 - (vc1**2 + vc2**2 + vc3**2))
            - kprod * (1 / gap_r - 1 / gap_rp)
            <= sqrt(nred**2 * Vb_ab**2 + kprod**2 / d_ab**4) * sqrt(dv2 + dr2),
            using=[naive_energy_bound_pair, cs_energy_bound_pair],
        )


@theorem
def energy_abs_bound_pair():
    """|E_pair(r,v) - E_pair(r',v')| <= sqrt(nred^2 Vb_ab^2 + kprod^2/d_ab^4) sqrt(dv2+dr2),
    E_pair(r,v) = nred/2 |v|^2 - kprod/|r|."""
    with given(*EXIT_GIVEN, example=EXIT_EXAMPLE):
        swapped = energy_diff_bound_pair.where(
            [
                (r1, rc1),
                (r2, rc2),
                (r3, rc3),
                (rc1, r1),
                (rc2, r2),
                (rc3, r3),
                (v1, vc1),
                (v2, vc2),
                (v3, vc3),
                (vc1, v1),
                (vc2, v2),
                (vc3, v3),
            ]
        )
        a = show(
            nred / 2 * (v1**2 + v2**2 + v3**2 - (vc1**2 + vc2**2 + vc3**2))
            - kprod * (1 / gap_r - 1 / gap_rp)
            <= sqrt(nred**2 * Vb_ab**2 + kprod**2 / d_ab**4) * sqrt(dv2 + dr2),
            using=[energy_diff_bound_pair],
        )
        b = show(
            -(
                nred / 2 * (v1**2 + v2**2 + v3**2 - (vc1**2 + vc2**2 + vc3**2))
                - kprod * (1 / gap_r - 1 / gap_rp)
            )
            <= sqrt(nred**2 * Vb_ab**2 + kprod**2 / d_ab**4) * sqrt(dv2 + dr2),
            using=[swapped],
        )
        return a and b


# --- Gpair = |r x v|^2 is Lipschitz in (r, v) with constant
#     2 Dl_ab Vb_ab sqrt(Vb_ab^2 + Dl_ab^2) ---

Cxp, Cyp, Czp = _cross(r1, r2, r3, v1, v2, v3)
Ccxp, Ccyp, Cczp = _cross(rc1, rc2, rc3, vc1, vc2, vc3)
Gpair = Cxp**2 + Cyp**2 + Czp**2
Gpairp = Ccxp**2 + Ccyp**2 + Cczp**2


@theorem
def sqrtG_bound_pair():
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        r_mag = sqrt(r1**2 + r2**2 + r3**2) <= Dl_ab
        show(r_mag, using=[Dl_ab])
        v_mag = sqrt(v1**2 + v2**2 + v3**2) <= Vb_ab
        show(v_mag, using=[Vb_ab])
        rc_mag = sqrt(rc1**2 + rc2**2 + rc3**2) <= Dl_ab
        show(rc_mag, using=[Dl_ab])
        vc_mag = sqrt(vc1**2 + vc2**2 + vc3**2) <= Vb_ab
        show(vc_mag, using=[Vb_ab])
        cb1 = cross_product_bound.where(
            [(ax, r1), (ay, r2), (az, r3), (bx, v1), (by, v2), (bz, v3)]
        )
        a = show(sqrt(Gpair) <= Dl_ab * Vb_ab, using=[cb1, r_mag, v_mag])
        cb2 = cross_product_bound.where(
            [(ax, rc1), (ay, rc2), (az, rc3), (bx, vc1), (by, vc2), (bz, vc3)]
        )
        b = show(sqrt(Gpairp) <= Dl_ab * Vb_ab, using=[cb2, rc_mag, vc_mag])
        return a and b


@theorem
def sum_sqrtG_bound_pair():
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        return show(sqrt(Gpair) + sqrt(Gpairp) <= 2 * Dl_ab * Vb_ab, using=[sqrtG_bound_pair])


@theorem
def cross_diff_identity_pair():
    dCx, dCy, dCz = _cross(r1 - rc1, r2 - rc2, r3 - rc3, v1, v2, v3)
    eCx, eCy, eCz = _cross(rc1, rc2, rc3, v1 - vc1, v2 - vc2, v3 - vc3)
    a = show(Cxp - Ccxp == dCx + eCx)
    b = show(Cyp - Ccyp == dCy + eCy)
    c = show(Czp - Cczp == dCz + eCz)
    return a and b and c


@theorem
def rev_cross_bound_pair():
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        rev = reverse_triangle_3d.where(
            [(Px, Cxp), (Py, Cyp), (Pz, Czp), (Qx, Ccxp - Cxp), (Qy, Ccyp - Cyp), (Qz, Cczp - Czp)]
        )
        ident = cross_diff_identity_pair
        return show(
            sqrt(Gpair) - sqrt(Gpairp)
            <= sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2),
            using=[rev, ident],
        )


@theorem
def spin_step1_case_pos_pair():
    with given(*FLOOR_GIVEN, sqrt(Gpair) >= sqrt(Gpairp), example=FLOOR_POS_EXAMPLE):
        diffC_norm = sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
        sum_sqrtG = sqrt(Gpair) + sqrt(Gpairp)
        rev_claim = sqrt(Gpair) - sqrt(Gpairp) <= diffC_norm
        show(rev_claim, using=[rev_cross_bound_pair])
        with given(rev_claim):
            mul1 = mul_nonneg.where(
                [(Cm, sum_sqrtG), (Pm, sqrt(Gpair) - sqrt(Gpairp)), (Qm, diffC_norm)]
            )
            step_a = show(
                (sqrt(Gpair) - sqrt(Gpairp)) * sum_sqrtG <= diffC_norm * sum_sqrtG, using=[mul1]
            )
        sum_claim = sum_sqrtG <= 2 * Dl_ab * Vb_ab
        show(sum_claim, using=[sum_sqrtG_bound_pair])
        with given(sum_claim):
            mul2 = mul_nonneg.where([(Cm, diffC_norm), (Pm, sum_sqrtG), (Qm, 2 * Dl_ab * Vb_ab)])
            step_b = show(diffC_norm * sum_sqrtG <= diffC_norm * (2 * Dl_ab * Vb_ab), using=[mul2])
        return step_a and step_b


@theorem
def neg_lhs_nonpos_pair():
    with given(*FLOOR_GIVEN, sqrt(Gpair) < sqrt(Gpairp), example=FLOOR_EXAMPLE):
        sum_sqrtG = sqrt(Gpair) + sqrt(Gpairp)
        neg_part = sqrt(Gpair) - sqrt(Gpairp) <= 0
        show(neg_part)
        mul = mul_nonneg.where([(Cm, sum_sqrtG), (Pm, sqrt(Gpair) - sqrt(Gpairp)), (Qm, 0)])
        return show((sqrt(Gpair) - sqrt(Gpairp)) * sum_sqrtG <= 0, using=[mul, neg_part])


@theorem
def neg_rhs_nonneg_pair():
    with given(*FLOOR_GIVEN, sqrt(Gpair) < sqrt(Gpairp), example=FLOOR_EXAMPLE):
        diffC_norm = sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
        return show(diffC_norm * (2 * Dl_ab * Vb_ab) >= 0, using=[Dl_ab, Vb_ab])


@theorem
def spin_step1_case_neg_pair():
    with given(*FLOOR_GIVEN, sqrt(Gpair) < sqrt(Gpairp), example=FLOOR_EXAMPLE):
        diffC_norm = sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
        sum_sqrtG = sqrt(Gpair) + sqrt(Gpairp)
        return show(
            (sqrt(Gpair) - sqrt(Gpairp)) * sum_sqrtG <= diffC_norm * (2 * Dl_ab * Vb_ab),
            using=[neg_lhs_nonpos_pair, neg_rhs_nonneg_pair],
        )


@theorem
def cross_diff_term1_bound_pair():
    """|(r-r') x v| <= sqrt(dr2) Vb_ab."""
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        cb = cross_product_bound.where(
            [(ax, r1 - rc1), (ay, r2 - rc2), (az, r3 - rc3), (bx, v1), (by, v2), (bz, v3)]
        )
        v_mag = sqrt(v1**2 + v2**2 + v3**2) <= Vb_ab
        show(v_mag, using=[Vb_ab])
        mul = mul_nonneg.where([(Cm, sqrt(dr2)), (Pm, sqrt(v1**2 + v2**2 + v3**2)), (Qm, Vb_ab)])
        return show(
            sqrt(
                ((r2 - rc2) * v3 - (r3 - rc3) * v2) ** 2
                + ((r3 - rc3) * v1 - (r1 - rc1) * v3) ** 2
                + ((r1 - rc1) * v2 - (r2 - rc2) * v1) ** 2
            )
            <= sqrt(dr2) * Vb_ab,
            using=[cb, v_mag, mul],
        )


@theorem
def cross_diff_term2_bound_pair():
    """|r' x (v-v')| <= Dl_ab sqrt(dv2)."""
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        eC = cross_product_bound.where(
            [(ax, rc1), (ay, rc2), (az, rc3), (bx, v1 - vc1), (by, v2 - vc2), (bz, v3 - vc3)]
        )
        rc_mag = sqrt(rc1**2 + rc2**2 + rc3**2) <= Dl_ab
        show(rc_mag, using=[Dl_ab])
        mul = mul_nonneg.where([(Cm, sqrt(dv2)), (Pm, sqrt(rc1**2 + rc2**2 + rc3**2)), (Qm, Dl_ab)])
        return show(
            sqrt(
                (rc2 * (v3 - vc3) - rc3 * (v2 - vc2)) ** 2
                + (rc3 * (v1 - vc1) - rc1 * (v3 - vc3)) ** 2
                + (rc1 * (v2 - vc2) - rc2 * (v1 - vc1)) ** 2
            )
            <= Dl_ab * sqrt(dv2),
            using=[eC, rc_mag, mul],
        )


@theorem
def diffC_rewrite_pair():
    dCx, dCy, dCz = _cross(r1 - rc1, r2 - rc2, r3 - rc3, v1, v2, v3)
    eCx, eCy, eCz = _cross(rc1, rc2, rc3, v1 - vc1, v2 - vc2, v3 - vc3)
    return show(
        sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
        == sqrt((dCx + eCx) ** 2 + (dCy + eCy) ** 2 + (dCz + eCz) ** 2),
        using=[cross_diff_identity_pair],
    )


@theorem
def diffC_tri_bound_pair():
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        dCx, dCy, dCz = _cross(r1 - rc1, r2 - rc2, r3 - rc3, v1, v2, v3)
        eCx, eCy, eCz = _cross(rc1, rc2, rc3, v1 - vc1, v2 - vc2, v3 - vc3)
        tri = triangle_3d.where([(Px, dCx), (Py, dCy), (Pz, dCz), (Qx, eCx), (Qy, eCy), (Qz, eCz)])
        return show(
            sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
            <= sqrt(dCx**2 + dCy**2 + dCz**2) + sqrt(eCx**2 + eCy**2 + eCz**2),
            using=[tri, diffC_rewrite_pair],
        )


@theorem
def diffC_sum_bound_pair():
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        dCx, dCy, dCz = _cross(r1 - rc1, r2 - rc2, r3 - rc3, v1, v2, v3)
        eCx, eCy, eCz = _cross(rc1, rc2, rc3, v1 - vc1, v2 - vc2, v3 - vc3)
        return show(
            sqrt(dCx**2 + dCy**2 + dCz**2) + sqrt(eCx**2 + eCy**2 + eCz**2)
            <= sqrt(dr2) * Vb_ab + Dl_ab * sqrt(dv2),
            using=[cross_diff_term1_bound_pair, cross_diff_term2_bound_pair],
        )


@theorem
def diffC_bound_claim_pair():
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        return show(
            sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
            <= sqrt(dr2) * Vb_ab + Dl_ab * sqrt(dv2),
            using=[diffC_tri_bound_pair, diffC_sum_bound_pair],
        )


@theorem
def cs_claim_pair():
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        cs = cauchy_schwarz_2d.where(
            [(a_cs, Vb_ab), (b_cs, Dl_ab), (p_cs, sqrt(dr2)), (q_cs, sqrt(dv2))]
        )
        return show(
            sqrt(dr2) * Vb_ab + Dl_ab * sqrt(dv2) <= sqrt(Vb_ab**2 + Dl_ab**2) * sqrt(dr2 + dv2),
            using=[cs],
        )


@theorem
def diffC_final_bound_pair():
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        return show(
            sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
            <= sqrt(Vb_ab**2 + Dl_ab**2) * sqrt(dr2 + dv2),
            using=[diffC_bound_claim_pair, cs_claim_pair],
        )


@theorem
def spin_step2_bound_pair():
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        diffC_norm = sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
        return show(
            diffC_norm * (2 * Dl_ab * Vb_ab)
            <= 2 * Dl_ab * Vb_ab * sqrt(Vb_ab**2 + Dl_ab**2) * sqrt(dr2 + dv2),
            using=[diffC_final_bound_pair, Dl_ab, Vb_ab],
        )


@theorem
def sq_diff_identity_pair():
    id1 = sqrt(Gpair) ** 2 == Gpair
    show(id1)
    id2 = sqrt(Gpairp) ** 2 == Gpairp
    show(id2)
    return show(
        Gpair - Gpairp == (sqrt(Gpair) - sqrt(Gpairp)) * (sqrt(Gpair) + sqrt(Gpairp)),
        using=[id1, id2],
    )


@theorem
def gg_minus_gcg_le_diffC_pos_pair():
    with given(*FLOOR_GIVEN, sqrt(Gpair) >= sqrt(Gpairp), example=FLOOR_POS_EXAMPLE):
        diffC_norm = sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
        return show(
            Gpair - Gpairp <= diffC_norm * (2 * Dl_ab * Vb_ab),
            using=[sq_diff_identity_pair, spin_step1_case_pos_pair],
        )


@theorem
def gg_minus_gcg_le_diffC_neg_pair():
    with given(*FLOOR_GIVEN, sqrt(Gpair) < sqrt(Gpairp), example=FLOOR_EXAMPLE):
        diffC_norm = sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
        return show(
            Gpair - Gpairp <= diffC_norm * (2 * Dl_ab * Vb_ab),
            using=[sq_diff_identity_pair, spin_step1_case_neg_pair],
        )


@theorem
def rev_cross_bound_g_swap_pair():
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        rev = reverse_triangle_3d.where(
            [
                (Px, Ccxp),
                (Py, Ccyp),
                (Pz, Cczp),
                (Qx, Cxp - Ccxp),
                (Qy, Cyp - Ccyp),
                (Qz, Czp - Cczp),
            ]
        )
        ident = cross_diff_identity_pair
        return show(
            sqrt(Gpairp) - sqrt(Gpair)
            <= sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2),
            using=[rev, ident],
        )


@theorem
def spin_step1_case_pos_swap_pair():
    with given(*FLOOR_GIVEN, sqrt(Gpairp) >= sqrt(Gpair), example=FLOOR_EXAMPLE):
        diffC_norm = sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
        sum_sqrtG = sqrt(Gpair) + sqrt(Gpairp)
        rev_claim = sqrt(Gpairp) - sqrt(Gpair) <= diffC_norm
        show(rev_claim, using=[rev_cross_bound_g_swap_pair])
        with given(rev_claim):
            mul1 = mul_nonneg.where(
                [(Cm, sum_sqrtG), (Pm, sqrt(Gpairp) - sqrt(Gpair)), (Qm, diffC_norm)]
            )
            step_a = show(
                (sqrt(Gpairp) - sqrt(Gpair)) * sum_sqrtG <= diffC_norm * sum_sqrtG, using=[mul1]
            )
        sum_claim = sum_sqrtG <= 2 * Dl_ab * Vb_ab
        show(sum_claim, using=[sum_sqrtG_bound_pair])
        with given(sum_claim):
            mul2 = mul_nonneg.where([(Cm, diffC_norm), (Pm, sum_sqrtG), (Qm, 2 * Dl_ab * Vb_ab)])
            step_b = show(diffC_norm * sum_sqrtG <= diffC_norm * (2 * Dl_ab * Vb_ab), using=[mul2])
        return step_a and step_b


@theorem
def gcg_minus_gg_le_diffC_real_pair():
    with given(*FLOOR_GIVEN, sqrt(Gpairp) >= sqrt(Gpair), example=FLOOR_EXAMPLE):
        diffC_norm = sqrt((Cxp - Ccxp) ** 2 + (Cyp - Ccyp) ** 2 + (Czp - Cczp) ** 2)
        id1 = sqrt(Gpairp) ** 2 == Gpairp
        show(id1)
        id2 = sqrt(Gpair) ** 2 == Gpair
        show(id2)
        ident_claim = Gpairp - Gpair == (sqrt(Gpairp) - sqrt(Gpair)) * (sqrt(Gpairp) + sqrt(Gpair))
        show(ident_claim, using=[id1, id2])
        return show(
            Gpairp - Gpair <= diffC_norm * (2 * Dl_ab * Vb_ab),
            using=[ident_claim, spin_step1_case_pos_swap_pair],
        )


@theorem
def gcg_minus_gg_real_bound_pair():
    with given(*FLOOR_GIVEN, sqrt(Gpairp) >= sqrt(Gpair), example=FLOOR_EXAMPLE):
        return show(
            Gpairp - Gpair <= 2 * Dl_ab * Vb_ab * sqrt(Vb_ab**2 + Dl_ab**2) * sqrt(dr2 + dv2),
            using=[gcg_minus_gg_le_diffC_real_pair, spin_step2_bound_pair],
        )


@theorem
def gcg_le_gg_trivial_pair():
    with given(*FLOOR_GIVEN, sqrt(Gpair) >= sqrt(Gpairp), example=FLOOR_POS_EXAMPLE):
        id1 = sqrt(Gpair) ** 2 == Gpair
        show(id1)
        id2 = sqrt(Gpairp) ** 2 == Gpairp
        show(id2)
        sqm = sq_monotonic.where([(Asm, sqrt(Gpairp)), (Bsm, sqrt(Gpair))])
        return show(Gpairp - Gpair <= 0, using=[sqm, id1, id2])


@theorem
def target_nonneg_pair():
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        return show(
            2 * Dl_ab * Vb_ab * sqrt(Vb_ab**2 + Dl_ab**2) * sqrt(dr2 + dv2) >= 0,
            using=[Dl_ab, Vb_ab],
        )


@theorem
def gcg_minus_gg_trivial_bound_pair():
    with given(*FLOOR_GIVEN, sqrt(Gpair) >= sqrt(Gpairp), example=FLOOR_POS_EXAMPLE):
        return show(
            Gpairp - Gpair <= 2 * Dl_ab * Vb_ab * sqrt(Vb_ab**2 + Dl_ab**2) * sqrt(dr2 + dv2),
            using=[gcg_le_gg_trivial_pair, target_nonneg_pair],
        )


@theorem
def floor_abs_bound_pair():
    """|Gpair - Gpairp| <= 2 Dl_ab Vb_ab sqrt(Vb_ab^2+Dl_ab^2) sqrt(dr2+dv2),
    Gpair = |r x v|^2, Gpairp = |r' x v'|^2."""
    with given(*FLOOR_GIVEN, example=FLOOR_EXAMPLE):
        if sqrt(Gpair) >= sqrt(Gpairp):
            with given(sqrt(Gpair) >= sqrt(Gpairp)):
                a = show(
                    Gpair - Gpairp
                    <= 2 * Dl_ab * Vb_ab * sqrt(Vb_ab**2 + Dl_ab**2) * sqrt(dr2 + dv2),
                    using=[gg_minus_gcg_le_diffC_pos_pair, spin_step2_bound_pair],
                )
                b = show(
                    Gpairp - Gpair
                    <= 2 * Dl_ab * Vb_ab * sqrt(Vb_ab**2 + Dl_ab**2) * sqrt(dr2 + dv2),
                    using=[gcg_minus_gg_trivial_bound_pair],
                )
                return a and b
        else:
            with given(sqrt(Gpair) < sqrt(Gpairp)):
                a = show(
                    Gpair - Gpairp
                    <= 2 * Dl_ab * Vb_ab * sqrt(Vb_ab**2 + Dl_ab**2) * sqrt(dr2 + dv2),
                    using=[gg_minus_gcg_le_diffC_neg_pair, spin_step2_bound_pair],
                )
                b = show(
                    Gpairp - Gpair
                    <= 2 * Dl_ab * Vb_ab * sqrt(Vb_ab**2 + Dl_ab**2) * sqrt(dr2 + dv2),
                    using=[gcg_minus_gg_real_bound_pair],
                )
                return a and b


@theorem
def the_gradient_bound_and_the_mean_value_inequality():
    """Both Lipschitz bounds the md names (E_pair and |r x v|^2), by direct difference instead of
    gradient + mean value. See the module docstring for why mean_value does not apply here, and
    `s2-exit-margin-lipschitz.md` section 4 (updated) for the corrected proof text.
    """
    return energy_abs_bound_pair() and floor_abs_bound_pair()


# =============================================================================================
# Exact vector micro-obligations (ADR 42, docs/specs/vectors.md). A vector is a fixed list of
# scalar formulas, so each claim below compiles to scalar claims that the checker reads. These
# are the vector norm, gradient-block and Cauchy-Schwarz facts used by md sections 4.2 to 4.4.
# The derivative identification (that the blocks are the gradient) is not re-derived: the closed
# proof above does not go through the gradient or the mean value inequality at all (see the
# module docstring). These stay as an alternate, independently checked characterization of the
# same two functions' local behaviour. Unknown names are plain identifiers only; no newline,
# space or operator is in a name.
# =============================================================================================

rv = vector(r1, r2, r3)
vv = vector(v1, v2, v3)


@theorem
def lagrange_identity_in_space():
    # |r x v|^2 + (r.v)^2 = |r|^2 |v|^2, the space case that md section 4.3 read by hand.
    return show(
        norm_squared(cross(rv, vv)) == norm_squared(rv) * norm_squared(vv) - dot(rv, vv) ** 2
    )


@theorem
def the_cross_product_is_at_most_the_product_of_the_lengths():
    # |r x v|^2 <= |r|^2 |v|^2: the polynomial form of |B(r, v)| <= |r||v| in md section 4.3.
    return show(norm_squared(cross(rv, vv)) <= norm_squared(rv) * norm_squared(vv))


@theorem
def cauchy_schwarz_for_vectors():
    # (r.v)^2 <= |r|^2 |v|^2, the vector Cauchy-Schwarz behind the two-term step of section 4.3.
    return show(dot(rv, vv) ** 2 <= norm_squared(rv) * norm_squared(vv))


@theorem
def the_triangle_inequality_for_the_vector_norm():
    return show(sqrt(norm_squared(rv + vv)) <= sqrt(norm_squared(rv)) + sqrt(norm_squared(vv)))


@theorem
def the_reverse_triangle_inequality_for_the_vector_norm():
    # | |r| - |v| | <= |r - v| in its two nonnegative halves; the R slot of md section 4.4.
    return show(
        sqrt(norm_squared(rv)) <= sqrt(norm_squared(rv - vv)) + sqrt(norm_squared(vv))
    ) and show(sqrt(norm_squared(vv)) <= sqrt(norm_squared(rv - vv)) + sqrt(norm_squared(rv)))


@theorem
def the_squared_norm_of_a_row_combination_expands():
    # |al r + be v|^2 = al^2 |r|^2 + 2 al be r.v + be^2 |v|^2: the exact row step of section 4.3.
    al, be = unknown("al"), unknown("be")
    return show(
        norm_squared(rv * al + vv * be)
        == al * al * norm_squared(rv) + 2 * al * be * dot(rv, vv) + be * be * norm_squared(vv)
    )


@theorem
def the_floor_gradient_squared_norm():
    # For w = r x v and G = |w|^2, the two gradient blocks are 2 v x w and 2 w x r, and
    # |grad G|^2 = 4 |w|^2 (|r|^2 + |v|^2). The derivative identification is the hand step.
    wv = cross(rv, vv)
    return show(
        norm_squared(cross(vv, wv) * 2) + norm_squared(cross(wv, rv) * 2)
        == 4 * norm_squared(wv) * (norm_squared(rv) + norm_squared(vv))
    )


@theorem
def the_pair_energy_gradient_squared_norm():
    # The 6-vector (k r / |r|^3, n v) of gradient blocks of E_pair has squared norm
    # k^2 / |r|^4 + n^2 |v|^2. The derivative identification is the hand step.
    nred, kprod = unknown("nred"), unknown("kprod")
    with given(norm_squared(rv) > 0):
        block = rv * kprod / (norm_squared(rv) * sqrt(norm_squared(rv)))
        full = vector(block[0], block[1], block[2], v1 * nred, v2 * nred, v3 * nred)
        return show(
            norm_squared(full)
            == kprod * kprod / (norm_squared(rv) * norm_squared(rv))
            + nred * nred * norm_squared(vv)
        )
