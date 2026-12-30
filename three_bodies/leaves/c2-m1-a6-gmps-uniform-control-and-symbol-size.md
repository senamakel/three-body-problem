# c2-m1-a6: reading GMPS for (U) and (LS), the named-constant task

Serves `CORE-c2-m1.md` section 6, "the single most promising next step": discharge the two
hypotheses (U) and (LS) by reading GMPS (Guardia, Martín, Paradela, Seara, "Hyperbolic dynamics
and oscillatory motions in the 3 Body Problem", arXiv:2207.14351v1, 107 pages) sections 5, 7, and
9 to 12, "with every constant named", or name the first step where a constant is not uniform.

**Status: named failure, not a proof.** GMPS does not make the needed constants numeric at any
point I read. This is not a gap in GMPS as a paper — asymptotic-in-Θ estimates with an unnamed
"constant independent of Θ" are the normal, correct way to state this kind of result, and nothing
here suggests GMPS's own claims are wrong. The gap is between that style of statement and what
(U)/(LS) as posed in `CORE-c2-m1.md` ask for: literal numeric constants `c1, c2, Theta_U` (U) or
literal functions `r_-, r_+` of the symbol (LS). Section 3 below names exactly where this happens
and why, with equation numbers throughout, so the next reader does not have to re-derive it.

## What was read, and what was not

Read in full, from the arXiv PDF (not the HTML, which truncates well before section 4 in every
fetch I tried — a tooling note, not a finding about the paper): pages 17-24 (all of section 4:
the unperturbed Hamiltonian, Proposition 4.2, Theorems 4.3/4.5, Proposition 4.6, Theorem 4.7),
pages 62-68 (section 9.1-9.2: the scattering maps and the isolating block), pages 84-92 (section
12.1-12.3: cone fields and the differential of the high-iterate return map), and pages 101-104
(Appendix C, Lemma C.2: the proof of Proposition 4.2's Fourier-coefficient formulas).

**Not read**: section 5 ("local behavior close to infinity and a parabolic Lambda Lemma", pp.
25-27ish), section 7 in its technical fixed-point-argument detail (pp. 32-61, beyond the
statement already captured via Theorem 4.3), section 10 ("a parabolic normal form", pp. 69-75),
section 11 ("the parabolic Lambda Lemma", pp. 76-83), and section 12.4 (pp. 92ish onward,
Proposition 6.5). None of these were needed to answer the specific question (U)/(LS) ask, once
section 4 and Appendix C made the pattern clear (section 2 below) — but a reader chasing a
*different* constant from this paper should not assume they were checked.

## 1. What GMPS does make fully explicit

Proposition 4.2 (p. 19, eq. 32-35) gives the leading Fourier coefficients of the Melnikov
potential with fully named, closed-form constants in the three masses:

    N2 = m2^4 (m0+m1)^5 / (m0^3 m1^3),     N3 = m2^6 (m0+m1)^7 (m1-m0) / (m0^5 m1^5)

and Theorem 4.5 (p. 22, eq. 45-46) gives the leading-order scattering map with named constants
`A1 = 3 N2/(8 L0)`, `A2 = -3 N2/(16 L0^2)`, `A3 = -15 N3 L0^3/(64 sqrt(2))`, and explicit fixed
points `eta0^j, xi0^j` (eq. 47) up to an `O(Theta^-3 log^2 Theta)` error. Appendix C, Lemma C.2
(pp. 101-104) derives these from explicit integrals `N(q,m,n)` (eq. 282-284), citing prior exact
computations in [DKdlRS19] for the leading term of each one, e.g. `N(0,1,1) = (pi/2) G0^-3`
exactly. So the *leading-order* dependence on the masses and `L0` that (U) and (LS) would need is
there, named, and traceable to a citation.

## 2. Where every remaining bound stops being numeric

Every error term past the leading order, in every place I read, has the same shape: a `C(i,j)` or
`C(i,j,k)` stated in prose as "a constant independent of Theta" (or independent of the base point,
or of `N`), multiplying a power of `Theta` or `G0` or an exponentially small factor, with the
constant itself never computed. Representative instances, by equation number:

- Proposition 4.2 (p. 20): `|d^i d^j R0| <= C(i,j) Theta^-2`, `|d^i d^j R1| <= C(i,j)
  Theta^(-1+3i+3j)/2`, `|d^i d^j d^k L^>=| <= C(i,j,k) Theta^(7/2+3(i+j))/2 exp(...)`: three
  separate unnamed `C`.
- Theorem 4.3 (p. 20, eq. 40-41) and Remark 4.4 (p. 21): eleven more bounds of the identical form,
  each with its own `C(i,j,k)`, `C(N)` or `C(k)`, "independent of Theta" but never a number.
- Theorem 4.5 (p. 22): `R^j(eta0,xi0) = O(Theta^-5, Theta^-4|eta0|)` and `|D^k R^j(z)| <= C(k)
  Theta^-5`: same pattern for the remainder of the scattering map itself, which is exactly the
  object (U) would need a uniform bound on.
- Section 9.1 (pp. 62-65, eq. 155, 157): the functions `P1, P2` in the scattering-map asymptotics
  satisfy `|d^i d^j P1| <= C(i,j) Theta^-6` and `|d^i d^k gamma^j| <= C(i,k) Theta^(-1/2-2(i+k))`,
  "for some constant(s)" both times.
- Section 9.2, Lemma 9.1-9.2 and the KAM application (pp. 65-67): the Birkhoff normal form and
  the invariant torus `T_*` carry constants `C1, C2` that are asserted nonzero and of a stated
  `Theta`-order, never computed, before the generic KAM theorem (Theorem 9.3, citing Herman) is
  invoked, which itself produces its invariant tori only up to an unnamed constant in its own
  measure-of-complement bound.
- Section 12.1-12.3, the cone-field estimates for the Bernoulli-shift conjugacy (pp. 84-92, e.g.
  eq. 228-256): every expansion/contraction rate is stated as `>= tau^(-3/5+C a)` or similar, with
  a generic unnamed `C`, `C̃`, or `a` (a small parameter never pinned to a number) appearing in
  essentially every display on these nine pages.

So (U)'s literal ask — `0 < c1 <= c2` and a `Theta_U` such that the bound holds for *every* orbit
and *all* real `t` — cannot be read off the paper by substitution: the leading order (section 1
above) would need to be combined with a fully quantified version of the Theorem 4.3 / Theorem 4.5
remainder bounds and the Theorem 4.7 isolating-block construction, and GMPS states all of those
only as "there exists a constant" rather than computing one. The same is true for (LS): the
paper's construction (Theorem 4.7's isolating block, section 12's cone fields) gives the symbolic
dynamics and its hyperbolicity, which almost certainly *implies* some apocentre-vs-symbol relation
of the shape (LS) wants, but GMPS never phrases or names such a function `r_-(omega)`, `r_+(omega)`
directly — producing one would mean re-deriving it from the isolating-block geometry, which is new
work, not a reading task.

## 3. What this means for the core

Per `CORE-c2-m1.md`'s own stated acceptance criteria, this is the "name the first step" outcome,
not the "prove (U) and (LS)" outcome — both are valid per that file's framing ("Either outcome
moves the core"). Concretely: a2 (c'), a3, a4, c4 Theorem 3, and c5-s2tail-A1 stay conditional on
"GMPS gives uniform control", because GMPS's published text proves the existence of the needed
constants (via Cauchy estimates on explicit, named leading-order formulas) without computing them,
and making them explicit would require redoing the quantitative bookkeeping GMPS itself did not
carry through — a different, and larger, task than reading.

Nothing here claims GMPS is wrong, incomplete, or that the repo's prior conditional leaves (a1-a5)
rest on anything false. It only sharpens exactly which single thing is still owed to turn them
from "conditional on an unread proof" into "conditional on a published theorem": a fully
quantitative version of Theorem 4.3's and Theorem 4.5's remainder bounds (not currently in the
literature as far as I read), not a citation that is sitting unread.
