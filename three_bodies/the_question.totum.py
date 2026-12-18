"""The whole question as one exact claim: can one method tell how any three bodies end up?

Three bodies pull on each other with Newton's gravity. Put in any exact start: any masses, any
places apart from each other, and any velocities in space. Is there one method that always stops,
and says rightly how they end up? **Nobody is known to know.** If there is no such method, this
cannot be proved.

It is `general_theorem.totum.py` with nothing left over: what that shows is part of an answer, and
its `what_is_left_is_open` is the rest. This file only asks. Nothing builds on it, and the tree
does not call it, so the list of open steps stays as it was.

Model: x_i'' = sum over j of G m_j (x_j - x_i) / r_ij^3 in three directions, with totum's own
gravity, for point masses. `d` is how near counts as a hit. Any units that fit together will do.

The answers, for all time after the start:

1. Two hit: they come closer than 101/100 of d. In each other answer no two ever come closer than
   d. Between the two either is right, as no method is known that tells whether two only just touch.
2. They stay together: no distance ever gets above some size.
3. One leaves for good: it gets farther than any size from the other two, which stay within one.
4. All three part for good: each distance gets above any size, and stays above it.
5. One keeps swinging out: they get farther apart than any size again and again, and come back
   below one size again and again.

A motion ends only where two bodies meet, so "unless the motion ends first" matters only for a hit.
Where two meet exactly, each of the three hit answers counts as right. That makes the question no
easier: whichever two it is shows by following the motion until a distance is below 101/100 of d,
which then always comes.

`the_question.py` prints the claim in totum's words, and checks that two solved halves would solve
it. Note 188 says why it is asked in this way. It needs a totum that has `tells` (ADR 73).
"""

from totum import *

# The strength of gravity, the masses, and how near counts as a hit.
G = unknown("G")
m1 = unknown("m1")
m2 = unknown("m2")
m3 = unknown("m3")
d = unknown("d")
# The places (x, y, z) and velocities (u, v, w) of the three bodies, and a clock.
x1 = unknown("x1")
y1 = unknown("y1")
z1 = unknown("z1")
u1 = unknown("u1")
v1 = unknown("v1")
w1 = unknown("w1")
x2 = unknown("x2")
y2 = unknown("y2")
z2 = unknown("z2")
u2 = unknown("u2")
v2 = unknown("v2")
w2 = unknown("w2")
x3 = unknown("x3")
y3 = unknown("y3")
z3 = unknown("z3")
u3 = unknown("u3")
v3 = unknown("v3")
w3 = unknown("w3")
t = unknown("t")
# The start: exact places and velocities.
x10 = unknown("x10")
y10 = unknown("y10")
z10 = unknown("z10")
u10 = unknown("u10")
v10 = unknown("v10")
w10 = unknown("w10")
x20 = unknown("x20")
y20 = unknown("y20")
z20 = unknown("z20")
u20 = unknown("u20")
v20 = unknown("v20")
w20 = unknown("w20")
x30 = unknown("x30")
y30 = unknown("y30")
z30 = unknown("z30")
u30 = unknown("u30")
v30 = unknown("v30")
w30 = unknown("w30")
# Any size, any time, and a size that there is.
N = unknown("N")
T = unknown("T")
R = unknown("R")
# The squares of the distances, now and at the start.
s12 = (x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2
s13 = (x3 - x1) ** 2 + (y3 - y1) ** 2 + (z3 - z1) ** 2
s23 = (x3 - x2) ** 2 + (y3 - y2) ** 2 + (z3 - z2) ** 2
b12 = (x20 - x10) ** 2 + (y20 - y10) ** 2 + (z20 - z10) ** 2
b13 = (x30 - x10) ** 2 + (y30 - y10) ** 2 + (z30 - z10) ** 2
b23 = (x30 - x20) ** 2 + (y30 - y20) ** 2 + (z30 - z20) ** 2
# The distances.
r12 = sqrt(s12)
r13 = sqrt(s13)
r23 = sqrt(s23)
apart = says(always=[r12 >= d, r13 >= d, r23 >= d])
hit12 = ending("bodies 1 and 2 hit", says(once=[100 * r12 < 101 * d]))
hit13 = ending("bodies 1 and 3 hit", says(once=[100 * r13 < 101 * d]))
hit23 = ending("bodies 2 and 3 hit", says(once=[100 * r23 < 101 * d]))
stay = ending("they stay together", apart, says(always=[r12 <= R, r13 <= R, r23 <= R]), some=[R])
leaves1 = ending(
    "body 1 leaves for good",
    apart,
    says(always=[r23 <= R]),
    says(once=[r12 > N, r13 > N], always=[r12 > N, r13 > N], for_each=[N]),
    some=[R],
)
leaves2 = ending(
    "body 2 leaves for good",
    apart,
    says(always=[r13 <= R]),
    says(once=[r12 > N, r23 > N], always=[r12 > N, r23 > N], for_each=[N]),
    some=[R],
)
leaves3 = ending(
    "body 3 leaves for good",
    apart,
    says(always=[r12 <= R]),
    says(once=[r13 > N, r23 > N], always=[r13 > N, r23 > N], for_each=[N]),
    some=[R],
)
part = ending(
    "all three part for good",
    apart,
    says(once=[r12 > N, r13 > N, r23 > N], always=[r12 > N, r13 > N, r23 > N], for_each=[N]),
)
swing = ending(
    "one keeps swinging out and back",
    apart,
    says(once=[t > T, r12 + r13 + r23 > N], for_each=[T, N]),
    says(once=[t > T, r12 + r13 + r23 < R], for_each=[T]),
    some=[R],
)
# The bodies for totum's gravity, and a unit mass at each place, so that the pull on it is an
# acceleration.
bodies = use("interacting_bodies")
pull = bodies.gravity(G)
b1 = bodies.body(m1, [x1, y1, z1], [0, 0, 0])
b2 = bodies.body(m2, [x2, y2, z2], [0, 0, 0])
b3 = bodies.body(m3, [x3, y3, z3], [0, 0, 0])
p1 = bodies.body(1, [x1, y1, z1], [0, 0, 0])
p2 = bodies.body(1, [x2, y2, z2], [0, 0, 0])
p3 = bodies.body(1, [x3, y3, z3], [0, 0, 0])


def one_method_tells_how_three_bodies_end_goal():
    """One method says, for every exact start, how the three end up."""
    # Masses, gravity and the size of a hit are above zero, and no two bodies start in one place.
    # The distances now are above zero too, so that the pulls can be written down. That is not part
    # of the goal.
    # The example: masses 1 at rest on a 3, 4, 5 triangle.
    with given(
        G > 0,
        m1 > 0,
        m2 > 0,
        m3 > 0,
        d > 0,
        b12 > 0,
        b13 > 0,
        b23 > 0,
        s12 > 0,
        s13 > 0,
        s23 > 0,
        example=[
            G == 1,
            m1 == 1,
            m2 == 1,
            m3 == 1,
            d == 1,
            x1 == 0,
            y1 == 0,
            z1 == 0,
            x2 == 3,
            y2 == 0,
            z2 == 0,
            x3 == 0,
            y3 == 4,
            z3 == 0,
            x10 == 0,
            y10 == 0,
            z10 == 0,
            x20 == 3,
            y20 == 0,
            z20 == 0,
            x30 == 0,
            y30 == 4,
            z30 == 0,
        ],
    ):
        f12 = pull(p1, b2)
        f13 = pull(p1, b3)
        f21 = pull(p2, b1)
        f23 = pull(p2, b3)
        f31 = pull(p3, b1)
        f32 = pull(p3, b2)
        rates = [
            (x1, u1),
            (u1, f12[0] + f13[0]),
            (y1, v1),
            (v1, f12[1] + f13[1]),
            (z1, w1),
            (w1, f12[2] + f13[2]),
            (x2, u2),
            (u2, f21[0] + f23[0]),
            (y2, v2),
            (v2, f21[1] + f23[1]),
            (z2, w2),
            (w2, f21[2] + f23[2]),
            (x3, u3),
            (u3, f31[0] + f32[0]),
            (y3, v3),
            (v3, f31[1] + f32[1]),
            (z3, w3),
            (w3, f31[2] + f32[2]),
            (t, 1),
        ]
        # The goal has the answers, and no method. Give your own in method=..., with begins, keeps,
        # counts_down, and by if it goes on. Prove what each answer says in theorems above, and
        # name them in because.
        return tells(
            rates,
            start=[
                x1 == x10,
                y1 == y10,
                z1 == z10,
                u1 == u10,
                v1 == v10,
                w1 == w10,
                x2 == x20,
                y2 == y20,
                z2 == z20,
                u2 == u20,
                v2 == v20,
                w2 == w20,
                x3 == x30,
                y3 == y30,
                z3 == z30,
                u3 == u30,
                v3 == v30,
                w3 == w30,
                t == 0,
            ],
            endings=[hit12, hit13, hit23, stay, leaves1, leaves2, leaves3, part, swing],
            example=[
                G == 1,
                m1 == 1,
                m2 == 1,
                m3 == 1,
                d == 1,
                x1 == 0,
                y1 == 0,
                z1 == 0,
                x2 == 3,
                y2 == 0,
                z2 == 0,
                x3 == 0,
                y3 == 4,
                z3 == 0,
                x10 == 0,
                y10 == 0,
                z10 == 0,
                x20 == 3,
                y20 == 0,
                z20 == 0,
                x30 == 0,
                y30 == 4,
                z30 == 0,
                u1 == 0,
                v1 == 0,
                w1 == 0,
                u2 == 0,
                v2 == 0,
                w2 == 0,
                u3 == 0,
                v3 == 0,
                w3 == 0,
                u10 == 0,
                v10 == 0,
                w10 == 0,
                u20 == 0,
                v20 == 0,
                w20 == 0,
                u30 == 0,
                v30 == 0,
                w30 == 0,
                t == 0,
            ],
        )


@theorem
def one_method_tells_how_three_bodies_end():
    """The goal above, with the same given and the same claim. To prove it, move its body here."""
    return sorry(
        "one method of exact steps, the same for every exact start, always stops and says rightly "
        "how three bodies end up: one_method_tells_how_three_bodies_end_goal()"
    )
