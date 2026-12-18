"""Print the whole question in totum's words, and check that it can be split.

    uv run python three_bodies/the_question.py

`the_question.totum.py` has the goal, with no method. This asks it what it would give to `tells`,
and makes the statement from that, as a certificate has it. Then it takes two halves: the same
question for starts of which something is true, and for those of which it is not. Nobody has a
proof of either, so their statements are taken as if they were proved. The one step from the two
halves to the whole is checked, by totum's second checker and the code in it that checks any proof.
"""

import copy
import json
import sys
from pathlib import Path
from types import SimpleNamespace

from totum import certificates
from totum.evidence import gather
from totum.library import check_once
from totum.prover import Claim, Shown, _mentions, _now, _rates, _unknowns_in, nothing_given
from totum.witness import _motion, _Table

PROGRAM = Path(__file__).resolve().parent / "the_question.totum.py"
GOAL = "one_method_tells_how_three_bodies_end_goal"


def asked():
    """What the goal gives to `tells`, with what is given there."""
    names = check_once(PROGRAM).names
    goal, found = names[GOAL], []

    def told(rates, start, endings, example):
        found.append(SimpleNamespace(rates=_rates(rates), start=start, endings=endings))
        found[0].given = _now.given[:]

    place = goal.__globals__
    before = place["tells"]
    place["tells"] = told
    try:
        with gather("the question", goal.__code__), nothing_given():
            goal()
    finally:
        place["tells"] = before
    return found[0], SimpleNamespace(**names)


def statement(one, *more):
    """The statement of a question, as a certificate has it, with more given of the start."""
    free = {n for ending in one.endings for n in ending.some}
    free |= {n for ending in one.endings for part in ending.parts for n in part.for_each}
    given = [c for c in one.given if not _mentions(c.of, one.rates.keys() | free)] + [*more]
    said = [part for e in one.endings for p in e.parts for part in (*p.once, *p.always)]
    claims = [*one.start, *given, *said]
    exact = {n.number for n in _unknowns_in([*one.rates.values(), *(c.of for c in claims)])}
    table = _Table()
    shown = Shown(
        "tells", tuple(given), rates=one.rates, fixed=frozenset(exact - one.rates.keys() - free)
    )
    _, data = _motion(table, shown)
    number = {n.number: n for n in _unknowns_in([c.of for c in claims])}
    data |= {
        "rule": "tells",
        "given": [table.claim(c) for c in given],
        "start": [table.claim(c) for c in one.start],
        "throughout": [],
        "goal": [],
        "always": [],
        "endings": [
            {
                "name": ending.name,
                "some": [table.name(number[n]) for n in ending.some],
                "says": [
                    {
                        "each": [table.name(number[n]) for n in part.for_each],
                        "goal": [table.claim(c) for c in part.once],
                        "always": [table.claim(c) for c in part.always],
                    }
                    for part in ending.parts
                ],
            }
            for ending in one.endings
        ],
    }
    data["atoms"] = table.data()
    return json.loads(json.dumps(data))


def words(data):
    """The statement as totum's second checker prints it."""
    return certificates.in_words(certificates._read_statement(data))


def why_not(whole, question, yes, no):
    """Why a method for all starts does not follow from one for each half, or None if it does.

    The method for the whole asks `question`, a claim about the numbers of the start, and goes on as
    the method of `yes` or that of `no` does.
    """
    whole, at = copy.deepcopy(whole), {}
    for number, atom in enumerate(whole["atoms"]):
        if "name" in atom:
            at[atom["name"]] = number

    def here(half, formula):
        names = [atom.get("name") for atom in half["atoms"]]
        return [[value, [[at[names[n]], p] for n, p in term]] for value, term in formula]

    def goes_by(number, half):
        used = {n for _, of in half["given"] for _, term in of for n, _ in term}
        into = [
            [["1", [[at[atom["name"]], 1]]]] if n in used else None
            for n, atom in enumerate(half["atoms"])
        ]
        return {
            "statement": number,
            "into": into,
            "given": list(range(len(half["given"]))),
            "bounds": [],
            "steps": [["given", kind, here(half, of), False] for kind, of in half["given"]],
        }

    kind, of = yes["given"][-1]
    if not isinstance(question, Claim) or kind != question.kind:
        raise ValueError("what is asked has to be what the first half is given")
    whole["method"] = {
        "starts": [],
        "value": [],
        "keeps": [],
        "first": [],
        "count": None,
        "sure": [],
        "tree": {
            "ask": [kind, here(yes, of)],
            "value": [],
            "yes": goes_by(0, yes),
            "no": goes_by(1, no),
        },
    }
    before = [certificates._read_statement(half) for half in (yes, no)]
    try:
        certificates._check_tells(certificates._read_statement(whole), whole, before)
    except certificates.Refused as refused:
        return str(refused)
    return None


def spin(n):
    """How much the three turn about the z line at the start. It never changes."""
    rows = ((n.m1, n.x10, n.y10, n.u10, n.v10), (n.m2, n.x20, n.y20, n.u20, n.v20))
    rows += ((n.m3, n.x30, n.y30, n.u30, n.v30),)
    return sum(m * (x * v - y * u) for m, x, y, u, v in rows)


def main():
    """Print the claim, and whether its two halves would give it."""
    one, names = asked()
    whole = statement(one)
    print("\n".join(words(whole)))
    turns, rest = spin(names) > 0, spin(names) <= 0
    why = why_not(whole, turns, statement(one, turns), statement(one, rest))
    print()
    print("A method for starts that turn one way, and one for all others, would give one for every")
    print(f"start: {'checked' if why is None else 'REFUSED, ' + why}")
    return 0 if why is None else 1


if __name__ == "__main__":
    sys.exit(main())
