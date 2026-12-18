# 188. The question as one exact claim

[`the_question.totum.py`](../the_question.totum.py) writes down what this folder asks, as one claim
in totum:

> Is there one method that takes any exact start of three bodies, always stops, and says rightly
> how they end up?

It is open. The file has no proof and no new mathematics. It only asks, so that an answer can be
checked against exact words. It needs totum's `main` from 2026-12-18 or later, for the word `tells`
([ADR 73](https://github.com/tinyhumansai/totum/blob/main/docs/adr/0073-one-method-for-every-start.md)).

```sh
uv run totum --sorries three_bodies/the_question.totum.py   # one open step: the claim
uv run python three_bodies/the_question.py                   # the claim in totum's words, and the split
```

## What it says

A start is made of fractions: masses, places, velocities, the strength of gravity, and the size `d` of
a hit. A method is a finite list of exact steps on such numbers, the same for every start. It may
ask, add, multiply, divide, and keep numbers in mind, so it can do what any program can. It has to
stop, and to give one of nine answers, which is then true for all time after the start.

| Answer | What is then so |
| --- | --- |
| two hit (three answers, by which two) | they come closer than 101/100 of `d` |
| they stay together | no distance ever gets above some size |
| one leaves for good (three answers, by which) | it gets past any size, and the other two stay within some size |
| all three part for good | each distance gets past any size, for good |
| one keeps swinging out and back | again and again they are farther apart than any size, and again below one size |

In each answer but the first three, no two ever come closer than `d`.

## Why a hit has one percent of room

No method is known that tells whether two just touch or just miss: the smallest error changes the
answer, and following the motion never takes the error to zero. So the claim leaves room. Below `d`
it is a hit, from 101/100 of `d` on it is none, and between the two either is right.
`what_happens_to` gives its `hit` with about the same room.

## Every start has a right answer

Joined by reading, from what is shown here:

- If two come closer than `d`, a hit is right.
- If not, the motion goes on for ever (`only_a_collision_can_end_the_motion`). If its size stays below
  some number, they stay together. If it has no bound, but comes back below some number again and
  again, one keeps swinging out.
- What is left is a size that gets past every number for good. Then one leaves two that stay near, or
  all three part (`above_zero_energy_someone_leaves`, `what_is_left_at_zero_energy`,
  `what_goes_on_for_ever_is_one_of_three_kinds`).

Where two meet exactly the motion ends, and then each of the three hit answers counts as right.
Which two it was shows by following the motion, so that makes the question no easier.

## How it fits what is here

`the_general_theorem` gives an answer wherever it ends: for energy above 0, but for one rare case,
and for a hit or a leaver with speed to spare at any energy. `what_is_left_is_open`, node D, asks about the
rest at 0 and below. Put together by reading, the two would answer all of this question but that rare
case: energy above 0, where one leaves and the other two part with exactly no speed to spare. The tree
does not call this file, so the list of open steps is as it was.

## It can be split

`the_question.py` takes the same question for two halves of the starts: those that turn one way
about the z line, and all others. It takes both as solved, and totum's second checker then follows
the step to the whole. With halves that leave a start out, or that give another answer, it refuses.
Any question that a method can ask of the start splits it in this way. The energy is one over a distance,
so it has roots in it. A method compares squares there, and that split has not been written.

## What is missing in totum

A method can work from the numbers of the start, and totum can follow why it is right. It cannot
follow a method that **takes steps along the motion**: there is no way yet to say "by now the bodies are
within this error of these numbers". `what_happens_to` is such a method. So this claim can be asked
now, and totum cannot check an answer like that one until it has such a rule. ADR 73 says what that
would take. The words of the claim would stay as they are.
