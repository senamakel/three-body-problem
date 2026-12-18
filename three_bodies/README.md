# Three bodies: what can be proved about their fate?

Three bodies pull on each other by gravity. Their start is known exactly. Does one of them leave for
ever, or do they stay together? No formula answers this, and no method is known that always does.
This folder tries to prove as much of it as it can. It is open research, so **CI does not run it**.

```sh
uv run totum three_bodies/three_body_fates.totum.py   # about half a minute
```

## What there is

[`three_body_fates.totum.py`](three_body_fates.totum.py) follows three bodies with a proven bound on the
error, and stops when their fate is certain:

| Answer | What is proved |
| --- | --- |
| flies apart | The energy is above zero, so the three part, unless they collide first. |
| thrown out | One body is so far and so fast that the others can never pull it back, for as long as those two do not collide. |
| stays together | Two equal bodies mirror each other, and there is too little energy for any to leave. |
| undecided | Nothing. It says only that the steps or the bits ran out. |

The start has to be exact. One with an error, such as a state that `follow` gave, is refused.

[`three_body_ellipsoid.totum.py`](three_body_ellipsoid.totum.py) gives the same kinds of answers much faster. It
follows the shape of the error, and not only its size. Masses of 3, 4, and 5 at rest, a well-known hard start,
took it 8 to 14 seconds, where the first program took 806. Its bounds are argued in its
docstrings, and [`for_ever_step.totum.py`](for_ever_step.totum.py) shows them for every case.

## One function for any start

[`any_start.totum.py`](any_start.totum.py) joins the rest. It takes any exact start and how near is a hit. The masses
need not be alike, and nothing has to be lined up.

- `what_happens_to(rows, size)` goes on until the answer is **for ever**: *stay*, *part* (all three), *leaves* (one,
  and the two that are left are never that near), or *hit*. It may go on for ever itself: see below.
- `what_happens_to(rows, size, time)` always ends. It can also say *together*: up to that time, and no longer. Or
  that one *leaves* for good, unless two of them hit later.
- `places_at(rows, size, time, within)` gives where the three are then, as near as asked.

[`general_theorem.totum.py`](general_theorem.totum.py) says when it ends with no time given:

| Start | Does it end? |
| --- | --- |
| Energy above 0 | Yes, unless two of them part with exactly no speed to spare. Who leaves is known there too. |
| Any energy, and two hit | Yes. |
| Any energy, and one leaves two that are bound, with speed to spare | Yes. |
| Energy of 0 or below, and none of these | Only if `stay` finds it. **Whether any method can is open.** |

That theorem is **not finished**. One step is not shown, and it is a `sorry`:

| Step | What it is |
| --- | --- |
| Energy of 0 or below: do they stay together for ever? | **Open.** Nobody knows. |

[`the_question.totum.py`](the_question.totum.py) asks the whole question, at any energy, as one exact claim:
one method tells how any three bodies end up. [Note 188](notes/188-the-question-as-one-claim.md) says why it
is asked in that way.

The textbook facts that it rested on are now shown here, without the sources: that a motion is there
([`fact_a_motion_exists`](fact_a_motion_exists.totum.py), by polygons and `settles`), steady speeds above
energy 0, and that all three part at energy 0 if no one leaves with speed to spare
([`fact_zero_push`](fact_zero_push.totum.py), [`fact_zero_all_part`](fact_zero_all_part.totum.py),
[`fact_zero_one_leaves`](fact_zero_one_leaves.totum.py)). Besides that step, many theorems
are joined by reading, as "What to trust" below says. Each file lists its own joins. To list the steps:

```sh
uv run totum --sorries three_bodies/general_theorem.totum.py
```

The `fact_*` files show the textbook facts. Their word `settles` says that a number comes nearer and
nearer to some value. [`fact_what_is_left.totum.py`](fact_what_is_left.totum.py) uses it for the speed of a body that
flies off, and [`fact_a_motion_exists.totum.py`](fact_a_motion_exists.totum.py) for each number of a motion, as a limit of
polygons.
[`fact_steady_pairs.totum.py`](fact_steady_pairs.totum.py) shows that, with energy above zero, no body goes back and forth
between the other two for ever. One number never rises, and after some time it leaves no room for such a flight. So
[each body tends to a steady speed](fact_steady_speeds.totum.py).
[`fact_the_pair_returns.totum.py`](fact_the_pair_returns.totum.py) needs no limit. It shows that once one body has left, it is
always found out whether the other two ever hit. [`fact_stay_is_true.totum.py`](fact_stay_is_true.totum.py) shows that
`stay` is right, for both kinds of start that get it.

On 2026-12-11, [`any_start_map.py`](any_start_map.py) asked about 2,000 starts drawn at random, with hits at 1/1000 m,
no time given, and five minutes for each. It settled 1,805 for ever: 1,156 *leaves*, 423 *hit*, and 226 *part*. All 663
with energy above 0 are among them. The other 195 have energy below 0.
[`tree_what_is_left.totum.py`](tree_what_is_left.totum.py) sends those down a tree of questions. For 176 of them the three
are at about the same distance from each other at the start. Many need only more time.
[With two hours each](data/any_start_longer.csv), 106 of them were settled so far (75 *leaves*, 31 *hit*), 70 were not, and 19
had not ended when this was written.

**Can those that are left stay together for ever?** [`what_staying_needs.totum.py`](what_staying_needs.totum.py) shows
what every start that stays must do, such as have room enough for its energy and its spin.
[`what_staying_rests_on.totum.py`](what_staying_rests_on.totum.py) lists the known reasons to stay, and rules two
kinds of them out for starts with no symmetry (one step of each is in words). What is left is one number. If no two hit,
the three stay exactly if the far body turns back on each long trip, and the pair that it left keeps back a fixed share of
the energy each time. Nobody knows how to show that for every trip. None of the 195 has an exact symmetry now.
[`what_could_be_kept.totum.py`](what_could_be_kept.totum.py) tries the statements that one would hope are kept from one
turn to the next, on exact runs of [`what_could_be_kept_map.py`](what_could_be_kept_map.py), and refutes most of
them on named starts. [Note 8](notes/8-what-a-kept-quantity-would-be.md) says what is left.
[`kam_for_the_195.totum.py`](kam_for_the_195.totum.py) measures, with [`kam_map.py`](kam_map.py), how near each
start is to the two nested Kepler motions that KAM theorems start from, and [note 9](notes/9-kam-for-the-195.md)
says why KAM gives none of them a finite proof.

**What a proof would have to show.** [`the_end_state.totum.py`](the_end_state.totum.py) writes the question as a
formula, STAY and NOHIT, and builds the tree down to it. A proof is an induction over the turns of the far body,
with a set J of states: A, the start is in J; B, the motion carries J from one turn to the next; C, in J the pair
keeps back a fixed margin and no two hit. The induction and the step from the margin to staying are proved. B is
the one open leaf, and the volume that the motion keeps says what J has to be: a set made of whole motions. All
three leaves are closed for a mirror with spin below its floor, and for the shapes of Euler and Lagrange. For a
mirror in the window they are closed for one named start. For each of the 195 it says which sub-claim is needed,
and which were refuted by longer runs: 106, so far, and 89 are open.

**Every start with E < 0, as one tree.** [`negative_energy_tree.totum.py`](negative_energy_tree.totum.py) breaks the
question "what happens in the end, and what can be decided?" into 27 leaves: 18 proved, 1 refuted, 4 assumed, and 4
open. It covers each final motion (a hit; HE, PE, and OS, where one body goes out; and B, bounded). A hit and HE
always get a finite witness that they do not stay. A yes is known only in the symmetric families. For PE and OS no test
here says anything, and that is proved. Of the 1,337 starts with E < 0, 855 end at HE, 393 at a hit, and 89 are open.
[Note 11](notes/11-the-negative-energy-tree.md) says what is new.

[`leaves_a_and_c.totum.py`](leaves_a_and_c.totum.py) takes leaves A and C apart, for each kind of J: a number j, the
energy of the near pair, three spins, and the families. A is one exact sign. C has its margin and its no-hit part
proved, except that a margin of energy alone gives no distance. It finds that C holds at the turns only, so a hit
between two turns is one more open claim, B2, next to B. It takes about 3 minutes.

**Motions without a symmetry that stay.** Leaf B is open for every start without a symmetry.
[`leaf_b_without_symmetry.totum.py`](leaf_b_without_symmetry.totum.py) takes J to be one closed motion: a
motion that comes back to its own start, turned. It shows with exact bounds that a box of starts holds one,
for masses 100, 2, 1 near the triangle of Lagrange, and for masses 3, 4, 5. On each, the three stay between
two named distances for all time. The first has no symmetry at all, and that is shown too.
[`leaf_b_three_alike.totum.py`](leaf_b_three_alike.totum.py) does the same for masses 3, 4, 5 with no symmetry
at all; it takes about four minutes. **None of them is an exact start.** Each start is known to 15 or 18
digits, so leaf A holds for a start that is shown to exist, and for none of the 195.
[Note 12](notes/12-leaf-b-without-symmetry.md) says why this road was taken, and what stays open.

**How wide could J be?** [`who_leaves_nearby.totum.py`](who_leaves_nearby.totum.py) turns the question round. A start
that leaves or hits is in no J, so if one lies within delta of a start, no J holds the box of that half-width round
it. [`who_leaves_nearby_map.py`](who_leaves_nearby_map.py) moves each number of the 94 open starts by at most delta,
lets a float run guess which neighbours end soonest, and proves those with exact bounds. For 42 of the 94 a neighbour
within 1/1000 is proved to leave or hit, and for 24 one within 1/10^9. Three of the 94 were proved to end themselves
(1917, 1949, 1991), which leaves 91. For 52 no neighbour was proved, and most of those are two nested ellipses now.
No start is shown to stay. [Note 10](notes/10-leaf-b-another-way.md) says what this bounds and what it does not.

## A yes or a no for every start

"It leaves" shows up after finitely many steps. "It never leaves" does not, as one can always run a bit longer. So
a question about for ever can stay open. A question about a time T can not.
[`settled_by.totum.py`](settled_by.totum.py) takes an exact start, a time T, and a size d, and gives exactly one of:

| Answer | What is proved | For how long |
| --- | --- | --- |
| A, a hit | Two bodies, named, come within d (give or take 1%) before T. | It happened. |
| B, one leaves | One body, named, leaves for good. | For ever, unless the other two collide. |
| C, together at T | No two came within d, and the distances at T are between reported numbers. | Up to T, and **no longer**. |

[`settled_by_proof.totum.py`](settled_by_proof.totum.py) shows that one of them always comes, after finitely many
steps, and is true. It rests on facts from textbooks. It can be slow: starts that magnify small errors need
many digits.

[`the_tree.totum.py`](the_tree.totum.py) asks first what can be settled **for ever**, and needs no run for most of
it. The `tree_*` files show what its answers mean. New there: a mirror without spin always ends in a collision,
starts whose shape never changes, and two bodies of the three that can never leave.

Of 256 starts in four families, on 2026-12-11, with T = 100 s and d = 1/100 m: 245 got A, B, or C within two
minutes each. The other 11 are mirror starts that the tree shows to stay together for ever. `any_start` answers
those with no run. Among those that the
tree leaves open for ever, all got an answer up to T.

Whether "never leaves" can be shown for ordinary starts is an open problem.
[Note 7](notes/7-when-a-no-for-ever-is-possible.md) says for which kinds it can.

## The theorem

[`for_ever.totum.py`](for_ever.totum.py) states the goal as one theorem about any number of steps, and splits it
into smaller ones. All of it is in Python, with Totum's own [prover](https://github.com/tinyhumansai/litmas/blob/main/docs/specs/every-case.md). A step
that nobody has shown is a [`sorry`](https://github.com/tinyhumansai/litmas/blob/main/docs/specs/sorry.md). To see what is left, and what waits for it:

```sh
uv run totum --sorries three_bodies/for_ever.totum.py
```

| Part | What it says |
| --- | --- |
| [`for_ever_step`](for_ever_step.totum.py) | One step of the faster program keeps the true motion inside its bounds. |
| [`for_ever_time`](for_ever_time.totum.py) | Its steps reach every time, up to a collision if there is one. |
| [`for_ever_after`](for_ever_after.totum.py) | An answer that is given at some step is true from then on. |
| [`for_ever_rules`](for_ever_rules.totum.py) | The errors of the first program are no larger than it says, and vanish with more digits. |
| [`for_ever_escapes`](for_ever_escapes.totum.py) | The first program finds every body that leaves with speed to spare. |
| [`for_ever_staying`](for_ever_staying.totum.py) | Livelier motions that stay together. |
| [`for_ever_fence`](for_ever_fence.totum.py) | Starts with energy enough to part that never do, as a fence stands around them. |
| [`for_ever_fence_named`](for_ever_fence_named.totum.py) | One of those starts, written in whole numbers. It takes about 7 minutes. |
| [`for_ever_fence_kam`](for_ever_fence_kam.totum.py) | The inequality of the KAM theorem that the named start rests on, on fractions, and what is exact about start B2. [`kam_b2_map.py`](kam_b2_map.py) measures the rest; [`kam_b2_taylor.py`](kam_b2_taylor.py), [`kam_b2_fence.py`](kam_b2_fence.py), and [`kam_b2_curve.py`](kam_b2_curve.py) bound it, with Taylor models (note 9, section 6). |
| [`kam_b2_krawczyk`](kam_b2_krawczyk.py) | A Krawczyk test (the contraction mapping theorem, in Newton form) for a periodic orbit of B2's return map: one elliptic fixed point in a box, its period, and no low resonance. Refuses a wrong box and a wrong period (note 11). |
| [`for_ever_cases`](for_ever_cases.totum.py) | Every start, as a tree of yes-or-no questions. |

[`proof_of_the_ellipsoid`](proof_of_the_ellipsoid.totum.py) and [`proof_of_the_sums`](proof_of_the_sums.totum.py)
hold the algebra that several parts use. [`rare_starts`](rare_starts.totum.py) is about what a start picked at
random does.

**What to trust.** The prover checks each theorem for every case. It does not check these, and each file
says where it relies on them:

- *How theorems join.* That the names of one stand for the same things in the next was checked by reading.
- *That the programs compute the formulas.* This was checked by reading too, and by tests.
- *Facts from textbooks.* `general_theorem` rests on none as a `sorry`. Other files still have a few,
  such as Brouwer and Jordan. The `fact_*` files show the others, each with its own joins by reading.

An earlier version had the main steps checked by Lean as well, joins included. It was taken out on 2026-12-11 to
keep everything in one language. It is in the history of this folder.

## The questions

The goal is a method that decides the fate of *every* exact start. Each question has a note.

| # | Question | Answer so far |
| --- | --- | --- |
| [1](notes/1-are-the-answers-right.md) | Is every answer right? | Yes, for the formulas that the two programs compute, and up to facts from textbooks. The faults that the note lists are mended. |
| [2](notes/2-every-escape-is-found.md) | Does it stop for *every* start from which a body is thrown out with speed to spare? | Yes for the first program with no limit on steps and bits, up to facts from textbooks. Starts that need over 3000 digits are left out. |
| [3](notes/3-what-it-costs.md) | What does it cost? | A power of the number of steps. The steps can grow exponentially with the digits of the start. This is a proof by hand. |
| [4](notes/4-can-staying-together-be-proved.md) | Can a finite proof show that three bodies stay together for ever? | Yes for some starts with a mirror, also where a body has the energy to leave (one is [named](for_ever_fence_named.totum.py)), and for a few without one. Open for ordinary ones. |
| [5](notes/5-is-there-a-method-for-every-start.md) | Is there a method for every start? | Open for exact starts. Impossible if a start is known only by approximations. By hand, and not checked by an expert. |
| [6](notes/6-how-many-starts-are-settled.md) | How many starts does it settle in practice? | Of 1,600 starts with equal masses and no spin, 44% within 2,000 steps: 34.5% fly apart by their energy alone, and 9.1% are shown to throw a body out. Measured with the program as it was before its faults were mended. |
| [7](notes/7-when-a-no-for-ever-is-possible.md) | When can a finite calculation show that nobody ever leaves? | For two of the three bodies, on whole regions of starts. For all three, with some symmetry only. Otherwise not known. |
| [8](notes/8-what-a-kept-quantity-would-be.md) | Is there a quantity, kept from one turn of the far body to the next, that shows the three stay? | None found. Every candidate that a run can judge failed on a named start; what is left is the question itself, a symmetry, or a KAM torus that no finite calculation can put a start on. |
| [9](notes/9-kam-for-leaf-b-on-b2.md), [22](notes/22-b2-barrier.md) | Can a KAM curve close Leaf B for mirror start B2, where the third moves at 1/2? | Note 22 gives a computer-assisted proof using the Taylor models of note 9. Suspending the curve bounds every distance between 121/280 and 242/35. The analytic and separation arguments are by hand. |
| [9](notes/9-kam-for-the-195.md) | Can KAM show that one of the 195 starts stays? | No. For none of them can a KAM theorem's hypotheses be checked: mu >= 3/880, where the only known number is 1e-85, and the theorems for any masses give no number. 65 are two nested Kepler ellipses now. With 3 or 4 free numbers a start must lie *on* a torus, which is a Diophantine inequality for every k; no finite proof of that is known. [`kam_for_the_195.totum.py`](kam_for_the_195.totum.py) has the table. |
| [10](notes/10-leaf-b-another-way.md) | How wide could the set J of Leaf B be round an open start? | For 24 of the 94 open starts it cannot hold the box of half-width 1/10^9 round the start, and for 42 not that of 1/1000: an exact start that near is proved to leave or hit. Three of the 94 end themselves. For 52, mostly two nested ellipses, no neighbour was proved. No start is shown to stay. |
| [11](notes/11-the-negative-energy-tree.md) | With E < 0, what happens in the end, and what can be decided? | A tree of 27 leaves. A hit and HE always get a witness; a yes only in a family; for PE and OS nothing here can say. What is left is leaf B, and Herman's question. |
| [12](notes/12-leaf-b-without-symmetry.md) | Can leaf B be closed for a motion without a symmetry? | For three closed motions in boxes of starts, two of them with no symmetry at all, one with masses 3, 4, 5: proved, up to two textbook facts. For an exact start in fractions: no, and no step towards it is known. |
| [13](notes/13-j-monotone.md) | Which kept or monotone numbers could J be made of? (seven notes, 13-j-*) | None found. Proved: at far turns u·W is within a factor 5 of κ/R, so "u ≥ e" is the far body's reach ([monotone](notes/13-j-monotone.md)); a kept pair for 8 starts by the Hill wall, but no margin and no no-hit ([hill](notes/13-j-hill.md)); the pair spin torque, smaller than note 8's by R/r, and the spin-floor no-hit implication ([nohit](notes/13-j-nohit.md)); lemmas on an averaged j ([secular](notes/13-j-secular.md)); a box is followed exactly for hundreds of turns and then lost ([horizon](notes/13-j-horizon.md)); no library number or pair of numbers separates stayers from leavers ([data](notes/13-j-data.md)); no bound on one trip at a time can close B, as u goes up and down for ever on motions that stay ([trip](notes/13-j-trip.md)). |
| [14](notes/14-b-comparable.md) | Can leaf B be cut into smaller trees by kind of start? (14-b-*) | Cut, not closed. Trees for the comparable-size 130 ([comparable](notes/14-b-comparable.md)), the 65 nested ([nested](notes/14-b-nested.md)), the 30 planar ([planar](notes/14-b-planar.md)) the 7 one-energy ([oneenergy](notes/14-b-oneenergy.md)), the 23 three-spins ([spins](notes/14-b-spins.md)) and the 165 any-pair ([anypair](notes/14-b-anypair.md)). The kinds overlap. What is left in all of them: the changes of the margin must cancel from trip to trip, a spin floor must hold for no hit between turns, and the far body may change. |

## A family of unequal masses at fixed energy and angular momentum

[Note 23](notes/23-b-long-flight.md) estimates the phase change and derivatives
on a distant trip. [Note 24](notes/24-b-steering.md) gives a proposed construction
of infinitely many bounded returns. [Note 25](notes/25-b-unbounded-returns.md)
constructs unbounded returns and explains the limitation for computing the answer.
The infinite choices of velocities are not proved rational.

[`b_launch`](b_launch.py) evaluates rational data on the common launch curve.
[`b_flyby`](b_flyby.py) checks the signs of the limiting passage integrals.
The step from these limits to a fixed system of small positive masses is by hand.

[Note 26](notes/26-b-uniform-twist.md) gives the proposed derivative estimate
for arbitrarily large returns. [Note 27](notes/27-b-return-codes.md) uses it
to encode a sequence of integers in the maximum radii. [Note 28](notes/28-b-rational-launches.md)
counts rational launches giving a long return and then fast escape.
[Note 29](notes/29-b-threshold.md) studies the unique transition on a branch.

[`b_uniform_twist`](b_uniform_twist.totum.py) checks six scalar calculations.
[`b_return_code`](b_return_code.py) computes finite codes and precision bounds.
[`b_launch_denominators`](b_launch_denominators.py) finds fractions in supplied
intervals. [`b_threshold`](b_threshold.py) narrows a bracket using observations
with bounded error. The threshold and the existence of the physical intervals
still require the hand arguments.

[Note 31](notes/31-b-survivor-count.md) counts repeated returns inside a
specified region near the escape threshold. [`b_work_zeros`](b_work_zeros.py)
checks signs of the limiting work and its derivative over a full half-period.
[`b_survivor_cover`](b_survivor_cover.py) bounds the count given branch data.
[Note 32](notes/32-b-escape-law.md) gives a proposed limiting law for escape
after a fixed number of passages. [`b_escape_law`](b_escape_law.py) computes
the limiting shares and the error from sampling fractions.
[`b_escape_law.totum.py`](b_escape_law.totum.py) checks scalar identities.

## Polynomial boundaries in the full phase space

[Note 33](notes/33-b-algebraic-boundaries.md) studies polynomial
hypersurfaces tangent to the Newtonian field. [Note 34](notes/34-b-no-polynomial-region.md)
uses a path at fixed energy and spin to rule out compact collision-free
invariant regions with interior and a polynomial boundary.
[`b_free_flight`](b_free_flight.totum.py) checks seven scalar steps.

[Note 35](notes/35-b-orbit-jets.md) applies the obstruction to the
195 original starts, including sets of empty interior. To repeat the
exact Taylor rank computations in [`b_orbit_jets`](b_orbit_jets.py)
and [`b_polynomial_rank`](b_polynomial_rank.py), run

~~~sh
uv run python three_bodies/b_polynomial_rank.py --jobs 4
~~~

[Note 36](notes/36-b-any-degree.md) gives a proposed exceptional-set
theorem at any fixed degree. [`b_orbit_identities`](b_orbit_identities.totum.py)
checks four scalar steps in notes 35 and 36. The geometric and algebraic
arguments are by hand. Leaf B for sets tested only at turns remains open.

## Time and state on re-entry

[Note 37](notes/37-b-transit.md) bounds the time and size of a whole
excursion, including safety between crossings. [`b_transit`](b_transit.py)
checks returns and [`b_departure`](b_departure.py) checks escape.
[`b_transit.totum.py`](b_transit.totum.py) checks scalar steps. To repeat
the seven starts, including both boxes for draw 554, run

~~~sh
uv run python three_bodies/b_transit_sample.py --replay --jobs 5
uv run python three_bodies/b_margin_drop.py
~~~

The first command takes many minutes. Omitting `--replay` takes the
prefix boxes as given. The second checks the input inequalities
for the proof that two large turns are consecutive on draw 554.

[Note 38](notes/38-b-critical-time.md) studies time to maximum radius
and derivatives as the outer binding tends to zero. [Note 39](notes/39-b-reentry.md)
matches the incoming phase and gives a proposed distribution for returning
launches approaching the threshold. The handover argument there is conditional.

## Many returns

[Note 40](notes/40-b-many-fractions.md) gives rational counts for
whole lists of radius bands. `clustered_hits` in
[b_launch_denominators.py](b_launch_denominators.py) uses several
covers of the same interval midpoints to bound the number hit by
fractions of limited denominator. Run its arithmetic tests with
`uv run pytest tests/test_b_launch_denominators.py`.

[Note 41](notes/41-b-matched-limits.md) gives matching constraints
on the outward and inward limits of unbounded returns for arbitrary
positive masses. The search for an obstruction is described by hand.

## Motions sharing the same energy and spin

[Note 42](notes/42-b-retrograde.md) constructs matching parabolic
motions and repeating solutions on 20 sampled levels by a hand
argument with scalar checks. [Note 43](notes/43-b-sign-reversal.md)
checks two sign reversals and a safe return on draw 1181.
[Note 44](notes/44-b-velocity-fibres.md) changes velocities while
preserving the integrals. [Note 45](notes/45-b-distant-states.md)
excludes rational points on the large motions of note 42 on those
levels. Run from the root.

~~~sh
uv run totum --evidence three_bodies/b_pass_moments.totum.py three_bodies/b_pass_bounds.totum.py
uv run python three_bodies/b_match_level.py
uv run python three_bodies/b_level_radicals.py
uv run python three_bodies/b_radial_flip.py
uv run python three_bodies/b_level_escape.py --replay
uv run python three_bodies/b_sign_reversal.py --replay
~~~

The last two commands take several minutes. Without the replay
flag the escape check covers only the 45 immediate certificates,
and the sign reversal check assumes the saved trajectory boxes.
