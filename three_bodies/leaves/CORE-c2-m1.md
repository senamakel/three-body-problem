# Core c2-m1: M1 outside the polar band, judged

This note judges round 3 on core problem c2-m1. It reads the 14 leaves `c2-m1-*` in this folder.
It edits nothing else. No program was run for this note. The leaf verdicts and run counts below are
the ones the leaves and their reviewers report. Read in full for this note: `c2-m1-c4`, `c2-m1-b5`.
Read in their key sections: `c2-m1-b4` (sections 0, 1, 7 to 10), `c2-m1-a2` (status, 4.4, 5),
`c2-m1-a5` (sections 3 to 5), `c2-m1-c2` (sections 0, 7, 8). The other leaves are known from their
summaries and reviews only.

## 1. The core statement

Data. Rational masses `m_i, m_j, m_k > 0`, `G = 1`, hit distance `d > 0`, energy `E < 0`, and
NOHIT(d) on `[0, inf)`. Beyond the size `S1 = max(8 rho, 2C/K)` of `fact_what_is_left`, the far body
`k` sits at `R = |Y|` from the centre of the pair `{i, j}`. Every trip beyond S1 ends in a turn
(`R' = 0`, `R'' < 0`). Turn `n` has radius `R_n` and margin `u_n = I(t_n) - E`, with `I` the Kepler
energy of the pair. M1 assumes the nearest pair is `{i, j}` at every turn `n >= n0`. "Outside the
band" means distance at least `delta` from `Z_delta`. Planar orbits and `m_i = m_j` are included.

M1 (structural form). Find a set `J` with: (a) the start is in `J`, by a finite exact test; (b) the
motion carries `J` from turn to turn; (c) `u >= m > 0` on `J` at turns; (d) all gaps `>= d` on `J`.
Then `u_n >= m` for all `n`.

Equivalent form. At a far turn, `u_n R_n / B` is pinned between two positive constants (K6 Theorem S;
re-proved in a1). So M1 for one orbit holds exactly when `sup_n R_n < infinity`. The core is then
two statements:

* **(P)** For an explicit family `F` outside `Z_delta`, every fixed-pair NOHIT orbit from `F` has
  `sup_n R_n < infinity`, with a certificate (a) to (d).
* **(N)** Some NOHIT(d) orbit outside `Z_delta` keeps the same pair at every turn and has
  `liminf u_n = 0` (Chazy class OS+ with a fixed binary).

Main source: Guardia, Martin, Paradela, Seara (GMPS), arXiv:2207.14351. Leaves a2, b4 and b5 read
sections 1 to 4 (statements of Prop 4.2, Thm 4.3 and Thms 4.5 to 4.7), and b4 also read parts of
sections 6.1, 8, 9.1, 9.2 and Appendix C. **No leaf read the proofs of sections 5, 7, 10 to 12 or
Appendices A and B.** Everything below that uses GMPS rests on their stated theorems plus named joins.

## 2. Strategies and how far each got

### A. Pin the planar counterexample for unequal inner masses

| Leaf | Verdict | What it gives |
| --- | --- | --- |
| a1 margin iff bounded apocentres | proved-conditional, sound-with-fixes | `(275/686) B <= u R <= (345/343) B` at every far apocentre. So margin iff `sup R_n < inf`, and `liminf u_n = 0` iff `limsup R_n = inf`. K6's third-derivative sorry is removed (first derivative of `z/|z|^3` suffices). Also holds when the pair changes (B takes at most three values). 23 theorems, 3 sorries. |
| a2 GMPS dictionary | proved-conditional, sound-with-fixes (4 errors fixed) | (a) same nearest pair for all time, (b) pair size in `[c1 L0^2, c2 L0^2]` so NOHIT, (d) `E < 0`, planar, outside every band: all conditional on the uniform-control join U. (c) as worded fails without SEC (section radius beyond S1), which GMPS do not give. Corrected (c'), which is what M1 needs, is proved-conditional on U and LS. |
| a3 a fixed-pair OS+ orbit exists | proved-conditional, sound-with-fixes | For masses not all equal, with an unequal pair as the inner pair: a real planar start with `E < 0`, NOHIT, fixed pair, `limsup R_n = inf`, `liminf R_n < inf`. B+ starts lie nearby. Rests on 5 named sorries; the two real ones are `gmps_uniform_control` and `gmps_symbol_size`. |
| a4 no open certificate near the horseshoe | proved-conditional, sound-with-fixes | Every relatively open `W` meeting the GMPS set `X` holds a bounded-symbol point (margin) and an unbounded-symbol point (`liminf u_n = 0`). So no open test, no `J` with interior, no continuous Lyapunov function certifies M1 at a point of `cl(X)`, even at the periodic points where M1 is true. Four joins: J-top, J-sym, J-G, K6. |
| a5 which repo starts are in the regime | **reduced, escalated** | Exact facts on the 195 starts (30 planar, all `E < 0`, at least two unequal pairs each). The GMPS size is `L0 TE`, with `TE` conserved. Every GMPS threshold is existential; no numeric `Theta*` is printed. So the regime test decides no exact start. No start is shown in `X`. |

How far A got. The unequal planar counterexample to M1 as an all-orbit lemma is now written out in
the repo's own terms, conditional on GMPS's statements plus two extractions from proofs nobody read:
U (uniform pair size and gap floor on all of `X`) and LS (large symbol means far excursion). The bar on
open certificates near `cl(X)` follows from the same joins. Nothing reaches a rational start.

### B. Extend the counterexample to equal inner masses

| Leaf | Verdict | What it gives |
| --- | --- | --- |
| b1 odd harmonics vanish | proved-conditional, sound | `W(Y, -q) = W(Y, q)` exactly. The equal-mass Hamiltonian is pi-periodic in `g`. Every odd Legendre weight carries `(m_i - m_j)`. So `N3 = 0` for equal masses (the GMPS link itself is a sorry). 14 theorems, 3 sorries. |
| b2 second harmonic | proved-conditional, sound-with-fixes | The method in the task (residues) was wrong: the pole sits at the saddle. Correct leading term `(16 sqrt(pi)/3) Theta^-3 lambda^(3/2) e^(-2 lambda/3)`, nonzero. b4 later shows this channel is not the one that matters. |
| b3 eccentric binary | proved-conditional, sound | Statement corrected: the three Hansen terms sit at different powers of `lambda`. The leading first harmonic is `X_1^{2,2}(e0) = -3 e0 + ...`, with `X_1^{2,2}/e0 <= -1.91` on `(0, 4/5]` by a Taylor model with rigorous remainder. Found the `(l, g)` degeneracy: the first harmonic depends on `l + 2g` only. |
| b4 audit of where GMPS use N3 | **reduced, escalated** | `m0 != m1` is not used in the twist, the frequencies, the separation (48) or the two channels. `N3` only fixes the channel phase, places the elliptic points, and makes the excluded ball. At `N3 = 0` the two elliptic points become a **ring of zero rotation**, and two maps that both keep `|z|` fixed give no isolating block. The ring breakers are all of relative size `Theta^-3` or smaller, and every one lies at or below the error floors GMPS print (F9, F10, F11). Corrected hypothesis list H1 to H9. |
| b5 equal-mass OS+ orbit | **reduced, escalated** | Same picture from another side. The equal-mass channel is already in the GMPS chart (the `eta0` slope of `L^[1]`). The leading scattering maps commute. Lemma b5 follows from T1 (GMPS Thm 4.5 on an annulus), **T2 (rotation-breaking part of the channel difference)**, T3 (block at a zero of `Delta_J`), T4 (gaps, = J-G). 21 theorems, 4 sorries. |

How far B got. The question is sharp now but not answered. b4 and b5 agree, from two directions,
that the one new piece of analysis is a **second-order splitting estimate** for `m0 = m1`. b4's
version is the more precise: the linear-in-`z` first harmonic must be known to
`o(Theta^(-3/2)) e^(-a)`, and the power-law linear part to `o(Theta^-6)`. b4 also flags a possible
cancellation: the two `Theta^-3` parts scale differently in `L0`, so their sum vanishes for at most
one value of `nu^2 L0` (H6c, a reduction, not shown). Neither leaf found evidence that the equal-mass
(N) is false.

### C. Structural impossibility

| Leaf | Verdict | What it gives |
| --- | --- | --- |
| c1 certifying set with interior is non-wandering | proved-conditional (Liouville), sound-with-fixes | Compact forward-invariant `J`: `mu(J \ phi_t J) = 0`, a.e. recurrence, `int J` in the non-wandering set. A certificate invariant under the turn map is moved to a flow-invariant `R_{S,d}`. A sound open verifier that accepts any start forces the non-wandering set to have interior (Baire). |
| c2 two-dimensional invariant subsystems | **refuted** (sound-with-fixes) | The list has four systems, not three: the pair-axis isosceles family was missed. Corrected: all four lie in `Theta = 0` or in `Z_delta`. It does not explain the round 2 failures, which used averaged reductions, not fixed sets. |
| c3 Sigma_2 on computable starts | proved-conditional, sound-with-fixes | Sigma_2-hardness holds only under a new hypothesis J5 (the conjugacy is computable), which GMPS do not give. "Complete" only as a promise problem. Without J5: inside `X` the M1 set is meagre, dense and codense, so it is discontinuous everywhere on `X`. |
| c4 rescope node M1 | proved-conditional, sound-with-fixes | Per start, under M1's hypotheses, exactly one of (i) bounded diameter, with a compact forward-invariant `J` and a common margin; (ii) fixed-pair OS+ (node O); (iii) `S -> infinity` (nodes R, P). An open set of (i)-starts forces an open set of non-wandering points (Thm 2c, by Baire and Liouville, no GMPS). No open certificate of (i) exists at a point of `cl(X)` (Thm 3, from a4). Gives a replacement row for `LEAF_B.md`. |

How far C got. The obstruction side is the most solid result of the round. Thm 2c of c4 and c1 need
only textbook facts (Liouville, Baire, ODE continuation, all named sorries). They show that (P), read
with an open family `F`, is at least as hard as a local negative answer to Herman's question. Herman's
question is quoted, not read, in every leaf. Nothing rests on its wording; the leaves state their own
conclusion ("an open set of non-wandering points").

## 3. Refutations and corrected claims

Refuted outright:

1. **c2.** "Three 2-dimensional symmetric subsystems." There are four (pair-axis isosceles).

Claims of the plan or of first attempts that were found false and corrected:

2. **a5, first attempt.** "No repo start is in the regime for `Theta* > 7.48`." False: it used the
   osculating pair action, not the conserved `TE`. Start 341 has `2 TE = 7.76`.
3. **a2 (c) as worded.** Both S1 crossings between consecutive apocentres need SEC, which GMPS do not
   give. Replaced by (c'). a2 also fixed a wrong exponent: `r_Sigma = 2 K0^(2/3)/a^2`.
4. **b2.** The integral is a steepest-descent integral with a pole at the saddle, not a residue.
5. **b3.** No common `Theta^b`: the three Hansen terms carry `lambda^(3/2)`, `lambda^(1/2)`, `lambda^(-1/2)`.
6. **b5, first attempt.** H-twist ("bracket of h1, h2 nondegenerate") is false at leading order: the
   two maps commute there. The new chart at fixed `e0` and the second-harmonic channel are not needed.
7. **b4, first pass.** Ring-breaker sizes were the wrong way round. The plan's channel (1) (second
   harmonic) is not the ring breaker; it is relative `Theta^(-9/2)`.
8. **c3.** It uses the forward map `h`, not the inverse conjugacy, and needs J5.
9. **c1 and c4.** "M1 certificate with interior implies Herman-local negative" needed two repairs (turn
   map vs flow; uniform `S` and `d`). c4 also drops the pair clause on `J` and the use of `Z_delta`.

Constants. a1 proves `275/686` (about 0.401) as the lower sandwich constant, not K6's `2325/4802`
(0.484). K6's constant still rests on its own sorries. a2 uses `0.74 B/R <= u <= 1.01 B/R` beyond S1
from a repo lemma. a4 and c4 still cite 0.484. Only positivity is used anywhere, so no conclusion
changes. These leaves should cite a1 when they are next touched.

Stale cross-reference. c4 says leaves a1 and c1 were "not in this worktree, not read" when it was
written. They are here now. c4 re-proves the part of c1 it uses, so nothing breaks.

## 4. Did the core move?

Strictly: **the core is not closed, in either direction, and no rational start moved.**

* **(N), unequal inner pair.** Moved from "a published theorem, dictionary pending" to "written in the
  repo's terms, conditional on GMPS's statements plus U and LS". U and LS are extractions from proofs
  that no leaf read. That is real progress on bookkeeping, not on mathematics. It is not unconditional.
* **(N), equal inner pair.** Moved from "open" to "reduced to one named estimate" (b4 H6b, b5 T2): a
  second-order splitting estimate that GMPS do not supply. This is new mathematics and was not done.
  Whether the `Theta^-3` ring modulation is nonzero (H6c) is also not shown.
* **(P).** No certificate was found, and none was tried. What moved is its scope. With an open family
  `F`, (P) implies an open set of non-wandering points (c4 Thm 2c, no GMPS needed). Near `cl(X)` it is
  impossible (c4 Thm 3, a4, conditional on GMPS). So (P) can only be met by a **non-open, per-start**
  certificate (an exact periodic orbit, a torus with exact frequencies, an explicit bounded part of a
  hyperbolic set), or by a local negative answer to Herman.
* **The node.** c4's trichotomy recasts M1 from an all-orbit lemma into a per-start question, routed
  to (i) a non-open certificate, (ii) node O, (iii) nodes R and P. This is the most useful output.
  It is a proposal for `LEAF_B.md`; it was not applied (this note edits no other file).
* **Rational starts.** Untouched. No leaf shows a rational point in `X`, in `W^s(X)`, or outside
  `cl(X)` with a certificate. a5 shows the regime test cannot decide any exact start, because every
  GMPS threshold is existential.

In one line: the counterexample side is sharper, the obstruction side is proved from textbook facts,
and the two things that would close the core (U plus LS for unequal masses, a second-order splitting
for equal masses) are both still open.

## 5. Open joins, collected

Shared by a2, a3, a4, c3, c4, b5 (T4) and `c5-s2tail-A1` (J-G):

* **U / J-G / `gmps_uniform_control`.** On every orbit of `X`, for all time: `|Q| >= 2|q|` and
  `c1 L0^2 <= |q| <= c2 L0^2`.
* **LS / J-sym / `gmps_symbol_size`.** Bounded symbols give bounded excursions; symbols tending to
  infinity give apocentres tending to infinity.

Others: J-top (conjugacy is a homeomorphism onto `X` in the section), SEC (not needed for (c')),
J5 (computable conjugacy, c3 only), K6's own sorries (bypassed by a1), J-Liouville, J-cont, J-Baire,
J-margin (K3 hypotheses on a compact `J` not re-checked), and for equal masses T1, T2, T3 (= H5 to H7).

## 6. The single most promising next step

**Discharge U and LS by reading GMPS sections 5, 7 and 9 to 12.** It is one task, it is reading and
not new mathematics, and it is the hub: it turns a2 (c'), a3, a4, c4 Thm 3 and c5-s2tail-A1 from
"conditional on unread proofs" into "conditional on GMPS as a published theorem". It is also T4 of
the equal-mass route, so it is needed there too.

Precise statement (lemma `c2-m1-a6-gmps-uniform-control-and-symbol-size`):

> Let `m0 != m1`, `m2 > 0`, `L0` in `[1/2, 2]`, and `Theta >= Theta*`, with `X` and `P^M` as in GMPS
> Theorem 1.4. From the proofs in GMPS sections 5, 7 and 9 to 12, show, with every constant named:
>
> (U) There are `0 < c1 <= c2` and `Theta_U` such that for every orbit of `X` and all real `t`:
> `c1 L0^2 <= |q0(t) - q1(t)| <= c2 L0^2` and `|Q(t)| >= 2 |q0(t) - q1(t)|`, where `Q` is the far body
> from the centre of `{0, 1}`.
>
> (LS) There are increasing functions `r_-, r_+ : N -> (0, inf)` with `r_-(w) -> infinity`, such that
> the far-body apocentre on the `k`-th return of an orbit of `X` with symbol sequence `omega` lies in
> `[r_-(omega_k), r_+(omega_k)]`.
>
> Or name the first step of those sections where a constant is not uniform in time or in `omega`.

Either outcome moves the core. A proof makes (N) for unequal pairs depend only on GMPS's published
theorems. A named failure says exactly where the published construction does not give the
repo's fixed-pair, NOHIT(d) reading, and that is a finding the repo does not have now.

**Update, named failure:** read (section 4 in full, section 9.1-9.2, section 12.1-12.3, and
Appendix C's Lemma C.2) in
[c2-m1-a6-gmps-uniform-control-and-symbol-size.md](c2-m1-a6-gmps-uniform-control-and-symbol-size.md).
GMPS makes the leading-order dependence on the masses and `L0` fully explicit (Proposition 4.2,
Theorem 4.5, with named constants `N2`, `N3`, `A1`, `A2`, `A3`), but every error/remainder bound
past leading order, in every section read, is stated as "a constant independent of Theta" and
never computed — (U) and (LS) as posed need a fully quantitative version of Theorem 4.3's,
Theorem 4.5's and Theorem 4.7's remainder bounds that is not in the published text. a2 (c'), a3,
a4, c4 Theorem 3 and c5-s2tail-A1 stay conditional on that, not on an unread citation.

The harder and more valuable step after it is b4's H6b for `m0 = m1`: a second-order version of GMPS
Thm 4.3 with the linear-in-`z` first harmonic known to `o(Theta^(-3/2)) e^(-a)` and the power-law
linear part to `o(Theta^-6)`, followed by H6c (the `Theta^-3` ring modulation is not identically zero
in `L0`). That is the only piece of new mathematics standing between the round and an equal-mass
counterexample to M1.
