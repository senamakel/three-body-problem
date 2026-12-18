# The three-body problem

Three bodies start from an exactly known state. What becomes of them? This repository tries to
answer that for any start, and to prove that each answer is right. It is open research.

It is written in [totum](https://github.com/tinyhumansai/litmas), a language embedded in Python
with its own prover, which this repository uses as a library. All the work is in
[`three_bodies/`](three_bodies/README.md); start with its README.

## Where it stands

To take the work up, read [`STATUS.md`](STATUS.md).

`three_bodies/general_theorem.totum.py` says when the question has an answer that holds for ever. It
rests on one step that is not shown, and it is open:

| Step | What it is |
| --- | --- |
| Given exact fractions and nonpositive energy, can a finite calculation always decide boundedness? | **Open.** Energy alone does not decide it. See [note 15](three_bodies/notes/15-b-excursion.md) for counterexamples. |

[`the_question.totum.py`](three_bodies/the_question.totum.py) asks the whole question as one exact
claim, for any exact start and any energy. [Note 188](three_bodies/notes/188-the-question-as-one-claim.md)
says what it means, and what totum still needs before it can check an answer.

[Notes 23–25](three_bodies/notes/24-b-steering.md) propose a construction of bounded
motions and unbounded returns with the same rational masses, positions, energy and angular
momentum. Their limiting velocities are specified by approximation algorithms. Whether
the construction gives a bounded start with rational velocities remains open.

[Note 27](three_bodies/notes/27-b-return-codes.md) proposes a proof that boundedness
is Σ₂-complete for approximation programs even if every trip returns safely.
[Note 28](three_bodies/notes/28-b-rational-launches.md) counts exact fractions
giving a long return followed by escape. [Note 29](three_bodies/notes/29-b-threshold.md)
isolates the transition to escape on each selected branch. These arguments
are by hand and depend on [note 26](three_bodies/notes/26-b-uniform-twist.md).

[Note 31](three_bodies/notes/31-b-survivor-count.md) counts rational launches
that keep returning near the escape threshold. [Note 32](three_bodies/notes/32-b-escape-law.md)
proposes a limiting escape law for this family. The fraction returning again
after k close passages tends to binom(2k,k)/4^k in the specified limits,
with k fixed. This leaves the decision problem for individual fractions open.

[Notes 33–36](three_bodies/notes/36-b-any-degree.md) propose a restriction
on safe invariant sets described by polynomial signs. At any fixed degree
the starts they cover must lie in a proper algebraic subset. For the
[195 original starts](three_bodies/notes/35-b-orbit-jets.md), exact
Taylor ranks rule out this approach through degree six in the plane
and four in space, subject to the hand argument. This leaves open
certificates used only at turns.

[Note 37](three_bodies/notes/37-b-transit.md) gives a computer-assisted
argument for eight safe excursions from seven rational starts. On draw 554
the far body returns after more than a million time units. The binding
margin fell by a factor above 87 between successive turns beyond radius 64.
[Notes 38–39](three_bodies/notes/39-b-reentry.md) study the re-entry state
and a conditional induction allowing changes of far body. This leaves the
infinite itinerary of a prescribed fraction open.

[Note 40](three_bodies/notes/40-b-many-fractions.md) counts fractions
following whole lists of large trips in the family of note 24.
[Note 41](three_bodies/notes/41-b-matched-limits.md) gives a necessary
condition for unbounded returns at arbitrary masses. Two complete
motions must agree on the limiting binary orbit at infinity.

[Note 44](three_bodies/notes/44-b-velocity-fibres.md) gives two rational
starts at the same positions, energy and spin. Reversing just the inner
radial velocity changes bounded motion to permanent escape. For 20 sampled
levels [note 42](three_bodies/notes/42-b-retrograde.md) proposes a family of
repeating motions with arbitrarily large peaks approaching a zero-speed
escape. [Note 45](three_bodies/notes/45-b-distant-states.md) shows why
none of those particular motions can pass through a rational state.

Many theorems are joined by reading, not by the prover. Each file lists where. No outside expert
has reviewed the mathematics.

## Set up

It needs [uv](https://docs.astral.sh/uv/) and a checkout of totum's `main` beside this one, at
`../totum`. `pyproject.toml` installs it from there, editable, so a change to the prover is seen
here at once. A new rule of proof goes to totum as a pull request.

```sh
uv sync
uv run totum --sorries three_bodies/general_theorem.totum.py   # the steps that are not shown
uv run totum three_bodies/fact_zero_push.totum.py               # check one file
uv run pytest                                                      # the tests
uv run ruff check . && uv run ruff format --check .
```

## Where it came from

`three_bodies/` was `examples/three_bodies/` of totum, at commit `0d5b8e8c` of the branch
`three-body-proof` (draft pull request tinyhumansai/litmas#88). Its history is there.
