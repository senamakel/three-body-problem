# S2: the exit margin is Lipschitz on an enclosure

Status: **proved-conditional, no `sorry`**. The Lipschitz bound and the box implication are
proved, with explicit constants. They rest on four named hypotheses (H-box, H-vel, H-label, H-A
below) and, since 2026-12-29, on nothing else: the one `sorry` (the gradient + mean value step)
is closed by a direct difference bound instead, with no calculus involved (section 4.5). One of
the four hypotheses, H-A, is a gap in the repo, not in the proof: the notion A(x) is not defined
anywhere I could find. The statement as given needs three corrections (section 1).

Program: `three_bodies/leaves/s2-exit-margin-lipschitz.totum.py`. It runs: 59 theorems, zero
`sorry`, 41 resting on `given(...)` hypotheses (totum 0.13.0: `ok (59 theorems; resting 41 on
assumptions)`). The former single `sorry` (the calculus step) is replaced by 33 new theorems
(section 4.5) proving the same two Lipschitz bounds directly, by Cauchy-Schwarz on the function
difference rather than by bounding the gradient and invoking the mean value inequality — the
route the independent review in `s2-exit-margin-lipschitz.feature-retry.review.md` found totum's
`mean_value` structurally refuses (`E_pair` is not a polynomial in its unknowns; neither is `L_f`).
Eight further theorems are the exact vector micro-obligations of section 9; they are checked, and
remain as an alternate, independently checked characterization of the same two functions'
gradients (not used by the closing proof, kept for anyone who wants the derivative route later).

## Joins by reading, and sources

- `three_bodies/the_end_state.totum.py`: read, the docstring (reduction and tree) and the leaf
  theorems. It names a margin e, a set J, a number j with "E_pair - E >= j at a turn", and the
  pair floor. It does **not** define a vector j(x), s_ij, n_ij, k_ij, or A(x). So the margin
  vector below is **my reading** of the task text. This is a join by reading.
- `three_bodies/leaves/s2-jacobi-change-map.md` and `.totum.py`: read. Used: the rows of the map A,
  the entries in (0,1), and the metric identity `n|u|^2 + f|V|^2 = n'|u'|^2 + f'|V'|^2`.
- `three_bodies/leaves/m0-pair-floor-from-spin.md`: read. Used: the floor `r >= s^2/(2 kappa)`
  with s = q x u for `eps <= 0`. Here s_ij is the angular momentum of the pair, `s = n (r x v)`,
  `n` the reduced mass, `k = G m_a m_b`, so `s^2/(2 n k) = |r x v|^2 / (2 (m_a + m_b))` (G = 1).
  Chem theorem `the_pair_floor_has_the_inverse_total_mass`. This reading of s_ij, n_ij, k_ij is a join.
- `notes/93-b-state-errors.md`, `notes/108-b-tail-work.md`: **not read** here. Nothing rests on
  them. The remark in section 7 is the claim from the task text, quoted, not checked.
- Calculus facts, no longer used by the closing proof but kept as an alternate characterization:
  the mean value inequality on a convex set, differentiability on the box, and the identification
  of the gradient blocks. Textbook, not read from a source. The exact vector algebra of these facts
  is in the program (section 9): the space Lagrange identity, the cross-product norm bound,
  Cauchy-Schwarz for vectors, the triangle and reverse triangle, the row expansion, and the squared
  norms of the two gradient blocks.
- The closing proof (section 4.5) is independently proved for problemsoflife.xyz `c-3ad573fc9942`
  (github.com/tinyhumansai/totum issue #852): `energy_bound.totum.py`'s `energy_abs_bound` and
  `spin_bound.totum.py`'s `spin_abs_bound`, ported to this leaf's `(r, v)` pair-state variables
  (no Jacobi `z`/row reduction needed here).
- Float run (section 8) is a guess, not a proof.

## 1. Corrections to the statement

1. **The hypotheses must hold on the enclosure, not only on Sigma.** An enclosure of the exit
   state is a box in state space. It leaves Sigma and the (E,L) level. A Lipschitz bound "on
   Sigma" in the ambient norm does not follow from bounds on Sigma, because Sigma need not be
   convex and the chord leaves it. The lemma is stated on a convex set K that contains the
   enclosure. The conditions "all gaps >= d" and "diameter <= S + c" are asked of K. A box check
   gives them by interval arithmetic.
2. **A velocity bound is needed.** The gradient of E_pair contains the velocity. On the level it
   comes from the energy (H-vel). It is not free.
3. **The margin is the minimum of its parts, and the loss is `L w` with w a radius.** "Margin
   enclosure lower bound j_0" must be a lower bound for j at one **point** c (the centre of the
   enclosure, an exact rational), not for j on the box. If j_0 already bounded j on the box
   there would be no loss to account for.
4. **A(x) is undefined in the repo** (section 6). The lemma covers it by H-A.

## 2. Setting

Units G = 1. Masses m_i, m_j, m_k > 0, kappa = m_i + m_j, P = m_i m_j + m_i m_k + m_j m_k,
m_min the least mass. Dimension D_s = 2 or 3. State
`z = (q, Y, u, V)`, with `u = q-dot`, `V = Y-dot` (Jacobi variables of (i,j;k), centre of mass
removed). The norm is Euclidean: `|z|^2 = |q|^2 + |Y|^2 + |u|^2 + |V|^2`. (For the position
norm or the mass-weighted norm, see section 5.)

For the three pairs write the relative position and velocity as linear in z:

    pair   r = alpha q + beta Y     v = alpha u + beta V     (alpha, beta)
    ij     q                        u                        (1, 0)
    ik     Y + a q                  V + a u                  (a, 1),   a  = m_j/kappa
    jk     Y - a2 q                 V - a2 u                 (-a2, 1), a2 = m_i/kappa

(`the_third_gap_formula`, `q_prime_is_Y_plus_q_part` in the Jacobi file.) Row norm
`c_ab = sqrt(alpha^2 + beta^2)`: `c_ij = 1`, `c_ik = sqrt(1 + a^2)`, `c_jk = sqrt(1 + a2^2)`.
Since a, a2 < 1 (chem `the_entries_lie_in_the_unit_interval`), every `c_ab <= sqrt 2`
(chem `every_row_of_the_change_has_norm_squared_at_most_two`).
With the second row `(b, -c)` of the Jacobi map, `Y' = b q - c Y`, and `b^2 + c^2 < 2` as well.

Pair data: `n_ab = m_a m_b/(m_a + m_b)`, `k_ab = m_a m_b`, `kappa_ab = m_a + m_b >= m_min`.

## 3. The statement, corrected

**Hypotheses.** K is a convex subset of state space, with centre point c in K and radius w:
`K contained in the closed ball B(c, w)` (Euclidean). On K:

- **H-box.** every gap `|r_ab| >= d > 0` and every gap `|r_ab| <= Delta := S + c0` (c0 the
  constant "c" of the task, renamed to avoid the centre c).
- **H-vel.** `|v_ab| <= V_ab` for the three pairs. Sufficient: `H <= 0` on K (H the energy as a
  function of z), which gives `V_ab^2 = 2P/(n_ab d)` (section 4.1). So `V_ab <= sqrt(4P/(m_min d))`.
- **H-label.** The far-body label (hence which Jacobi triple is used, and R = |Y|) is the same
  at every point of K. (The hysteresis rule makes R jump when labels switch; see
  `s2-transversal-exit-section.md`.)
- **H-A.** The set of section values required by A is a fixed nonempty set Sigma_A of reals. If it
  depends on the state, replace the 1 in `L_R` below by 1 + (its Hausdorff Lipschitz constant).

**Margin vector.** With fixed thresholds theta (the margin e in the first slot, and the floors,
for example d, in the next three):

    j_0(z) = E_pair(z) - E - theta_E         E_pair = (1/2) n |u|^2 - k/|q|, pair (i,j); E is the orbit's energy, a constant
    j_ab(z) = |r_ab x v_ab|^2 / (2 kappa_ab) - theta_ab       the pair floor s^2/(2 n k) minus its threshold
    j_R(z) = dist(|Y|, Sigma_A) - theta_R
    mu(z) = min of the five.

(If the certificate wants E_pair of another pair, the formula for that pair is the same with the
row of that pair. Section 5.)

**Theorem.** On K, with `L_a` below:

    |j_a(z) - j_a(z')| <= L_a |z - z'|   for z, z' in K,   so   |mu(z) - mu(z')| <= Lip_j |z - z'|,  Lip_j = max_a L_a.

    L_E(ab)  = c_ab * sqrt( n_ab^2 V_ab^2 + k_ab^2 / d^4 )
    L_f(ab)  = c_ab * Delta * V_ab * sqrt(Delta^2 + V_ab^2) / kappa_ab
    L_R      = 1

and, for the pair (i,j), `c_ij = 1`. With `c_ab <= sqrt 2` and `1/kappa_ab <= 1/m_min`:

    Lip_j <= max( sqrt2 * sqrt(n^2 V^2 + k^2/d^4),  sqrt2 * Delta V sqrt(Delta^2 + V^2)/m_min,  1 )

and with `V^2 <= 4P/(m_min d)` this is an algebraic function of 1/d, Delta = S + c0, 1/m_min and the
masses (polynomial after using sqrt(x) <= (1 + x)/2). No dynamical input is used: only masses,
d, Delta, and the energy sign.

**Implication (the box lemma).** If `z_0` is any point of K (the exact centre) and
`mu_low <= mu(z_0)` is a proved lower bound, and `mu_low > Lip_j * w`, then `mu(z) > 0` for
every z in K, with `mu(z) >= mu_low - Lip_j w`. Per component, `j_a(z_0) > L_a w` gives
`j_a(z) > 0`. This is chem `a_margin_at_the_centre_beyond_the_loss_is_a_margin_at_every_point`.
The loss is exactly `Lip_j * w`, no hidden constant. If the enclosure is a box with half-widths
h_1..h_N in the coordinates of z, then `w = sqrt(sum h_i^2)`.

## 4. Proof

**4.1 Velocity bound.** In Jacobi variables `2T = n|u|^2 + f|V|^2` with f > 0, so
`n|u|^2 <= 2T`. The same holds for each pair, by the metric identity of the Jacobi file (chem
`one_pair_kinetic_energy_is_at_most_all_of_it`, `the_metric_is_carried`). So
`n_ab |v_ab|^2 <= 2T = 2(H + U)`. If `H <= 0` on K and all gaps are >= d, then
`U = sum m_a m_b / |r_ab| <= P/d`, so `|v_ab|^2 <= 2P/(n_ab d)`. Since
`1/n_ab = 1/m_a + 1/m_b <= 2/m_min`, `V_ab^2 <= 4P/(m_min d)`.

**4.2 E_pair.** On K (every gap >= d > 0) F = E_pair is smooth. For pair ab,
`F = (1/2) n |v|^2 - k/|r|` with r, v linear in z. Gradient in z: the u- and V-blocks of the
gradient are `n v alpha` and `n v beta` (norm `n |v| c`), the q- and Y-blocks are
`k r/|r|^3 alpha` and `k r/|r|^3 beta` (norm `k c/|r|^2`). The blocks are orthogonal, so
`|grad F|^2 = c^2 (n^2 |v|^2 + k^2/|r|^4) <= c^2 (n^2 V^2 + k^2/d^4)`. That is `L_E`. The exact
squared norm of the 6-vector of gradient blocks is chem `the_pair_energy_gradient_squared_norm`;
that these blocks are the derivative stays a hand step.

**4.3 The floor.** Put `w_ab = r x v`, so `G = |w_ab|^2` and `f = G/(2 kappa)`. Lagrange's identity
`|r x v|^2 + (r.v)^2 = |r|^2|v|^2` gives `|w_ab| <= |r||v| <= Delta V`. The plane case is chem
`lagrange_identity_in_the_plane`; the space case is now chem `lagrange_identity_in_space`. The
bilinear map `B(r,v) = r x v` has `|B(r,v)| <= |r||v|`, whose polynomial form is chem
`the_cross_product_is_at_most_the_product_of_the_lengths`; the summed bound
`|B(dr,v)+B(r,dv)| <= |dr||v|+|r||dv|` is by hand. It gives
`dG = 2 w . (B(dr, v) + B(r, dv))`, `|dG| <= 2|w| (|dr||v| + |r||dv|)`. Write `dz = (dq, dY, du, dV)`,
`s1 = |(dq, dY)|`, `s2 = |(du, dV)|`, `s1^2 + s2^2 = |dz|^2`. Then `|dr| <= c s1`, `|dv| <= c s2`
(row norm, Cauchy-Schwarz). By the two-term Cauchy-Schwarz (chem `cauchy_schwarz_for_two_terms`)
and its vector form (chem `cauchy_schwarz_for_vectors`, with the exact row expansion
`the_squared_norm_of_a_row_combination_expands`) `|v| s1 + |r| s2 <= sqrt(|r|^2 + |v|^2) |dz|`. So
`|grad G| <= 2 c |w| sqrt(|r|^2 + |v|^2) <= 2 c Delta V sqrt(Delta^2 + V^2)`, and dividing by
`2 kappa` gives `L_f`. The exact squared norm of the two gradient blocks of `G` is chem
`the_floor_gradient_squared_norm`: `|grad G|^2 = 4 |w|^2 (|r|^2 + |v|^2)`. That the blocks are the
derivative stays a hand step.

**4.4 R.** `R = |Y|`, `| |Y| - |Y'| | <= |Y - Y'| <= |z - z'|`. The two nonnegative halves of the
reverse triangle are chem `the_reverse_triangle_inequality_for_the_vector_norm`; the passage to the
distance to a nonempty set is a reading. So `L_R = 1`. No gap bound is needed.

**4.5 The Lipschitz bound, without gradients.** Sections 4.2 and 4.3 bound `|grad F|` and then
invoke the mean value inequality to reach `|F(x) - F(c)| <= sup |grad F| |x - c|`. totum's
`mean_value`/`_bound` rule refuses this for both functions: it requires the function and the
Lipschitz constant to be `_is_plain` (polynomial in unknowns), and `E_pair = (1/2)n|v|^2 - k/|r|`
has `k/|r|` (a root in the denominator), while `L_f`'s own constant `Delta V sqrt(Delta^2+V^2)` is
not plain either — the independent review in `s2-exit-margin-lipschitz.feature-retry.review.md`
confirmed this against totum commit `6f04e153`, and it still holds against totum 0.13.0 (the same
scalar/root-functions rule is unchanged).

Instead, both bounds are shown directly from the two function *values*, with no derivative, by
the same technique independently proved for problemsoflife.xyz `c-3ad573fc9942` (totum issue
#852): write the difference as kinetic-term-change plus potential-term-change (for `E_pair`) or
as two cross-product terms via `C(r,v) - C(r',v') = C(r-r',v) + C(r',v-v')` (for `G = |r x v|^2`,
bilinearity of the cross product), bound each piece by a triangle/reverse-triangle/Cauchy-Schwarz
chain using only the box hypotheses (H-box, H-vel; no gradient, no segment, no `mean_value` call),
then combine the two pieces by the 2-term Cauchy-Schwarz `cauchy_schwarz_2d`. For `G`, an extra
case split on the sign of `sqrt(G) - sqrt(G')` turns the squared-value bound into the needed
absolute-value bound (the same shape as `spin_abs_bound`'s case split). 33 new top-level theorems,
ending in `energy_abs_bound_pair` and `floor_abs_bound_pair`, combined by
`the_gradient_bound_and_the_mean_value_inequality` (name kept so the tree's `use()` call is
unchanged). Each rests only on H-box and H-vel (`uv run totum --evidence`), nothing else leaked.

This closes exactly what the `sorry` stood for (the `(r, v)`-level Lipschitz bound, "which lies in
the convex box" of `r, v`, not of the full Jacobi `z`). The row/`c_ab` step that turns an
`(r, v)`-Lipschitz bound into a `z`-Lipschitz bound (end of this section's original text, and
section 5) is unaffected — it was already pure algebra
(`every_row_of_the_change_has_norm_squared_at_most_two`), not calculus, and is not yet assembled
into one combined `z`-level theorem here; that assembly is the next step, not part of this
`sorry`.

**4.6 The box lemma.** `mu(z) >= mu(z_0) - Lip_j |z - z_0| >= mu_low - Lip_j w > 0`. QED.

## 5. E_pair for a changed Jacobi pair, and the norms

The change (i,j;k) to (i,k;j) is `z' = (A (x) I) z`, with `A = [[a, 1], [b, -c]]` on `(q,Y)` and the
same A on `(u,V)`. The new pair's E_pair is the function of z with row `(alpha, beta) = (a, 1)`:

    E_pair'(z) = (1/2) n' |u'|^2 - k'/|q'|,   n' = m_i m_k/kappa',  k' = m_i m_k,  q' = Y + a q,  u' = V + a u.

It is the pair (ik) case of section 4.2, so, in the old state z:

    Lip(E_pair') = sqrt(1 + a^2) * sqrt( n'^2 V'^2 + k'^2/d^4 ) <= sqrt2 * sqrt( n'^2 V'^2 + k'^2/d^4 ),
    V'^2 = 2P/(n' d)  (from H <= 0).

In the **new** coordinates z' the same function has Lipschitz constant `sqrt(n'^2 V'^2 + k'^2/d^4)`
(row (1,0)). Passing the enclosure from z to z' multiplies the radius by at most the spectral norm
`sigma_1 = sqrt((F^2 + sqrt(F^4 - 4))/2)` of A, with `F^2 = 1 + a^2 + b^2 + c^2 <= 4`, so
`sigma_1 <= 2` (Jacobi file section 5; `F^2 <= 4` since a, b, c < 1). The two routes agree:
the direct route has `c_ik <= sigma_1`, so it is the better constant. The mass-weighted norm
`n|q|^2 + f|Y|^2` is carried exactly by the change (norm 1), but the margin constants above are
in the plain Euclidean norm and no weighted version is claimed. To change from the weighted norm
`|.|_W` to the plain one on a ball use `sqrt(min(n,f)) |z| <= |z|_W <= sqrt(max(n,f)) |z|` (positions
part; the velocity part is the same with the same weights). This is a one-line remark by hand.
The Jacobi map, applied to an enclosure of width w in z, gives a new enclosure of radius at most
`sigma_1 w <= 2w`, so the loss at the new variables is at most `2 w` times the constant of the
new pair.

The ordered statement for the new pair, if the certificate for the next launch uses E_pair' as the
slot j_0: replace `j_0` by `E_pair' - E - theta_E`; everything else is unchanged.

## 6. What is not shown, and what is missing

- **A(x) is not defined** in `the_end_state.totum.py` or the leaves I read. H-A is the whole of what
  the lemma says about it: a fixed set of required section values. If A also asks other quantities
  (further thresholds on E, L, or on a rate), each needs its own Lipschitz constant, found as in
  section 4. The lemma then holds with the max over them.
- **Which thresholds theta and which pairs enter the certificate** is a join by reading (section
  "Joins"). The constants hold for any thresholds, since they do not depend on theta.
- **H-vel** needs `H <= 0` on all of K. On a box around an orbit point at energy E < 0 this holds
  if the box is thin: `H(z) <= E + Lip_H w`. That is a further small check, not carried out here.
  Without it the velocity bound can be taken from the box directly by interval arithmetic.
- The constants are not sharp for every K. The E bound is attained in the limit (section 8).
- The exact vector algebra of the gradient route is in the program: the space Lagrange identity,
  the cross norm bound, Cauchy-Schwarz for vectors, the triangle and reverse triangle, the row
  expansion, and the squared norms of the two gradient blocks (section 9). That route is no longer
  needed for the Lipschitz bound itself (section 4.5 closes it directly), so the derivative
  identification of those blocks and the summed bilinear cross bound are now unused, not blocking.
  The distance to `Sigma_A` (H-A, L_R) is still a reading, unaffected by this change.
- **Not yet assembled**: the row/`c_ab` conversion from the `(r, v)`-Lipschitz bound of section 4.5
  to a full `z`-Lipschitz bound (section 5), and the combination of `L_E`, `L_f`, `L_R` into one
  `Lip_j` and the box lemma of section 3/4.6 into a single checked theorem. Each piece is proved;
  gluing them is mechanical algebra, not attempted here.

## 7. What this does not do

The lemma turns one box and a margin value at one point into a certified margin on the box. The loss
is `Lip_j * w`. It closes **one launch**: the next launch needs a box again, and w there is the
output of the validated segment, not of this lemma. The task text, quoting notes 93 and 108 (not
read here), says independent error radii at each step can have a divergent sum. This lemma does
not change that. M1 (propagation through the induction) stays open and is not served here.

## 8. Float evidence

200,000 random draws in the plane (masses 10^-1.5 to 10^1.5, scales 10^-1 to 10^1, states with
H <= 0 kept, d the least gap in the sample, Delta the greatest, V from 4.1), gradients by central
differences, all three pairs. The largest ratio of |grad F| to the stated L was 1.000002 for
E_pair (finite-difference error on a bound that is attained when |v| = V and r is near its
floor) and 0.92 for the floor. A guess only. The proofs are 4.2 and 4.3.

## 9. What the vector program checks, and what it does not

The vectors feature (ADR 42, `docs/specs/vectors.md`) writes a fixed-size vector as a list of
scalar formulas, so each claim below compiles to scalar claims that the checker reads. Eight
theorems are added at the end of the program. They are exact algebra, with plain unknown names,
and every original theorem and hypothesis is unchanged.

| theorem | exact claim |
| --- | --- |
| `lagrange_identity_in_space` | `|r x v|^2 = |r|^2 |v|^2 - (r.v)^2` in `R^3` |
| `the_cross_product_is_at_most_the_product_of_the_lengths` | `|r x v|^2 <= |r|^2 |v|^2` |
| `cauchy_schwarz_for_vectors` | `(r.v)^2 <= |r|^2 |v|^2` |
| `the_triangle_inequality_for_the_vector_norm` | `|r + v| <= |r| + |v|` |
| `the_reverse_triangle_inequality_for_the_vector_norm` | `|r| <= |r - v| + |v|`, and the same with `r`, `v` swapped |
| `the_squared_norm_of_a_row_combination_expands` | `|al r + be v|^2 = al^2|r|^2 + 2 al be r.v + be^2|v|^2` |
| `the_floor_gradient_squared_norm` | `|grad G|^2 = 4 |r x v|^2 (|r|^2 + |v|^2)`, `G = |r x v|^2` |
| `the_pair_energy_gradient_squared_norm` | `|(k r/|r|^3, n v)|^2 = k^2/|r|^4 + n^2 |v|^2`, for `|r| > 0` |

These close the VE joins `D-LAG` (Lagrange in space, the cross norm bound, the vector
Cauchy-Schwarz) and `D-DIST` (the reverse triangle) in `m1-extract-s2-exit-margin-lipschitz.md`, as
exact algebra. **They did not close the leaf on their own** — they characterize the gradients, and
the gap was never the algebra of the gradients, it was the step from a gradient bound to the
Lipschitz bound itself (the mean value inequality), which totum's scalar Taylor/mean-value rule
refuses for non-polynomial functions:

- The derivative identification is not in totum. A vector is data, not a function; there is no
  gradient, supremum, or segment term. The two gradient norms above are exact identities about the
  blocks once the blocks are named, not proofs that the blocks are derivatives.
- The summed bilinear cross bound `|B(dr,v)+B(r,dv)| <= |dr||v|+|r||dv|` is by hand; only its two
  exact ingredients (the cross norm bound and the triangle) are checked.
- The mean value inequality on the convex box is a multivariable analytic step outside the
  language. The scalar Taylor and mean-value rules are polynomial and one-runner only and refuse
  `E_pair = (1/2)n|v|^2 - k/|r|` (a root and an inverse) and the root-valued constants `L_E`,
  `L_f`.

**This is why section 4.5 now takes a different route** (direct difference bounds, no gradient, no
`mean_value`) instead of trying to push the gradient route further: the gradient route is
structurally blocked in the current language, not merely unproved. `A(x)`, H-A, H-label, H-box,
and H-vel remain the structural or reading gaps of sections 1 and 6; the distance to `Sigma_A` is
still a reading of an infimum over a set. Those are unrelated to the former `sorry` and are not
touched by this change.

So the status is: proved-conditional on H-box/H-vel/H-label/H-A, zero `sorry`, non-strict (the
hypotheses and A(x) gap remain). The vector theorems above are machine-checked and kept as an
alternate characterization; the leaf's `sorry` is closed by the theorems of section 4.5, not by
these.
