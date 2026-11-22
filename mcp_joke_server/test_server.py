import random

from server import JOKES, mcp, pick_joke, random_joke


def test_pick_joke_returns_known_joke():
    assert pick_joke() in JOKES


def test_pick_joke_is_deterministic_with_seeded_rng():
    assert pick_joke(random.Random(1)) == pick_joke(random.Random(1))


def test_tool_returns_known_joke():
    assert random_joke() in JOKES


def test_server_name():
    assert mcp.name == "joke-server"
