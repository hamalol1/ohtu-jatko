import pytest

from parser import parse
from player import Player


def player(team="NYR", goals=15, assists=5):
    return Player("Test Player", team, goals, assists)


@pytest.mark.parametrize(
    ("query", "candidate", "expected"),
    [
        ("team = NYR", player(team="NYR"), True),
        ("team = NYR", player(team="PHI"), False),
        ("goals >= 10", player(goals=10), True),
        ("goals < 20", player(goals=20), False),
    ],
)
def test_parse_predicates(query, candidate, expected):
    assert parse(query).test(candidate) is expected


def test_parse_and_combines_conditions():
    matcher = parse("team = NYR and goals >= 10 and goals < 20")

    assert matcher.test(player(team="NYR", goals=15))
    assert not matcher.test(player(team="NYR", goals=20))
    assert not matcher.test(player(team="PHI", goals=15))


def test_parse_or_preserves_and_precedence():
    matcher = parse(
        "team = PHI and assists >= 10 and goals < 10 "
        "or team = EDM and points >= 50"
    )

    assert matcher.test(player(team="PHI", goals=9, assists=10))
    assert not matcher.test(player(team="PHI", goals=10, assists=10))
    assert matcher.test(player(team="EDM", goals=30, assists=20))
    assert not matcher.test(player(team="EDM", goals=30, assists=19))
    assert not matcher.test(player(team="NYR", goals=50, assists=10))


def test_not_binds_to_the_next_predicate():
    matcher = parse("not team = NYR and goals >= 10 or team = EDM")

    assert matcher.test(player(team="PHI", goals=10))
    assert not matcher.test(player(team="NYR", goals=10))
    assert matcher.test(player(team="EDM", goals=0))


@pytest.mark.parametrize(
    "query",
    [
        "",
        "team =",
        "team = NYR and",
        "goals > 10",
        "or team = NYR",
        "team = NYR or",
        "not",
        "team = NYR AND goals >= 10",
    ],
)
def test_parse_rejects_malformed_queries(query):
    with pytest.raises(ValueError):
        parse(query)
