"""The whole question says what it should, and two solved halves would solve it."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from the_question import asked, spin, statement, why_not, words

ANSWERS = [
    "bodies 1 and 2 hit",
    "bodies 1 and 3 hit",
    "bodies 2 and 3 hit",
    "they stay together",
    "body 1 leaves for good",
    "body 2 leaves for good",
    "body 3 leaves for good",
    "all three part for good",
    "one keeps swinging out and back",
]


@pytest.fixture(scope="module")
def question():
    return asked()


@pytest.fixture(scope="module")
def halves(question):
    one, names = question
    turns, rest = spin(names) > 0, spin(names) <= 0
    return turns, statement(one, turns), statement(one, rest)


def test_it_asks_for_one_method_for_every_exact_start(question):
    said = words(statement(question[0]))
    assert any(line.startswith("there is one method of exact steps") for line in said)
    answers = [line.split("'")[1] for line in said if line.startswith("the answer")]
    assert answers == ANSWERS
    [given] = [line for line in said if line.startswith("given: ")]
    # Only what is so of the exact numbers of the start. What moves is not limited.
    assert not {"x1", "s12"} & set(given.replace("*", " ").split())
    [exact] = [line for line in said if "are exact numbers" in line]
    assert {"G", "d", "m1", "m2", "m3", "x10", "w30"} <= set(exact.replace(",", "").split())


def test_each_answer_but_a_hit_keeps_them_apart(question):
    endings = {ending.name: ending for ending in question[0].endings}
    for name in ANSWERS[3:]:
        assert endings[name].parts[0].for_each == ()
        assert len(endings[name].parts[0].always) == 3
        assert endings[name].parts[0] is endings["they stay together"].parts[0]


def test_two_solved_halves_would_solve_it(question, halves):
    turns, yes, no = halves
    assert why_not(statement(question[0]), turns, yes, no) is None


def test_halves_that_do_not_cover_every_start_would_not(question, halves):
    turns, yes, _ = halves
    whole = statement(question[0])
    missing = "a proof assumes what it may not"
    assert why_not(whole, turns, yes, yes) == missing
    strictly = statement(question[0], spin(question[1]) < 0)
    assert why_not(whole, turns, yes, strictly) == missing


def test_a_half_with_another_answer_would_not(question, halves):
    turns, yes, no = halves
    whole = statement(question[0])
    whole["endings"][3]["name"] = "they stay near"
    assert why_not(whole, turns, yes, no) == "that method gives an answer that is not one here"
