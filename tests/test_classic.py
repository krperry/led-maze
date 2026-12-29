"""The hidden path: the eight programs."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from classic import (BACK, GREEN, PLACE, PROGRAMS, RED, SONG, START_FINISH,
                     TURN, Hidden, beside, make_path, next_to)
from players import OVER


def begun(program=1, seed=1, **how):
    game = Hidden(program, seed, **how)
    for mark in game.marks:
        assert game.press(mark)
    game.update(SONG + 0.02)
    game.take_events()
    return game


def follow(game):
    """The next right square."""
    way = game.path if game.goals[game.who] == game.path[-1] \
        else game.path[::-1]
    return way[way.index(game.at[game.who]) + 1]


def bad(game):
    return next(s for s in beside(game.at[game.who]) if not game.right(s))


def wait(game):
    game.update(SONG + 0.02)


def test_squares():
    assert beside(1) == [2, 6] and beside(25) == [20, 24]
    assert beside(13) == [8, 14, 18, 12]
    assert next_to(5, "east") is None and next_to(6, "west") is None
    for a in range(1, 26):
        for b in beside(a):
            assert a in beside(b)


def test_paths_can_be_walked():
    for seed in range(300):
        path = make_path(random.Random(seed))
        assert 7 <= len(path) <= 13 and len(set(path)) == len(path)
        assert all(b in beside(a) for a, b in zip(path, path[1:]))
        far = abs((path[0] - 1) // 5 - (path[-1] - 1) // 5) + abs(
            (path[0] - 1) % 5 - (path[-1] - 1) % 5)
        assert far >= START_FINISH


def test_the_markers_come_first():
    game = Hidden(1, 3)
    assert game.state == PLACE
    assert not game.press(game.marks[1])
    assert game.press(game.marks[0]) and game.press(game.marks[1])
    assert game.state == TURN and game.moving    # the song
    assert not game.press(follow(game))
    wait(game)
    assert game.press(follow(game))


def test_right_steps_go_on_to_the_end():
    game = begun()
    while game.state != OVER:
        assert game.who == GREEN
        game.press(follow(game))
        wait(game)
    assert game.winner == GREEN and game.at[GREEN] == game.path[-1]
    assert game.at[RED] == game.path[0]


def test_a_mistake_changes_the_turn():
    game = begun()
    game.press(follow(game))
    wait(game)
    stands = game.at[GREEN]
    game.press(bad(game))
    assert game.who == RED and game.at == [stands, game.path[0]]
    assert game.mistakes == [1, 0]


def test_jumps_and_edges_are_mistakes():
    for square in (None, 1):
        game = begun()
        game.at[0] = 25 if square else game.path[0]
        game.press(square)
        assert game.mistakes[GREEN] == 1


def test_the_clock():
    game = begun()
    game.update(9.9)
    assert game.who == GREEN
    ticks = [e for e in game.events if e[0] == "tick"]
    assert len(ticks) >= 18 and ticks[0] != ticks[1]
    game.update(0.2)
    assert game.who == RED and game.mistakes[GREEN] == 1
    game = begun(limit=0)
    game.update(60)
    assert game.who == GREEN


def test_blind_alleys():
    seen = 0
    for seed in range(30):
        game = begun(2, seed)
        for blind, way_back in game.alleys.items():
            seen += 1
            assert blind in beside(way_back) and blind not in game.path
            game.at[GREEN], game.who = way_back, GREEN
            assert game.right(blind)
            game.at[GREEN] = blind
            assert [s for s in beside(blind) if game.right(s)] == [way_back]
    assert seen > 20


@pytest.mark.parametrize("program", [3, 4, 6, 8])
def test_back_to_start(program):
    game = begun(program)
    first = game.who
    game.press(follow(game))
    wait(game)
    game.press(bad(game))
    assert game.state == BACK and game.who == first
    assert not game.press(game.goals[first])
    assert game.press(game.starts[first])
    assert game.at[first] == game.starts[first] and game.state == TURN
    assert game.who == (first if program == 6 else 1 - first)


def test_opposite_start():
    game = begun(7)
    assert game.who == RED and game.starts == game.goals[::-1]
    while game.state != OVER:
        game.press(follow(game))
        wait(game)
    assert game.winner == RED and game.at[RED] == game.starts[GREEN]


@pytest.mark.parametrize("program", PROGRAMS)
def test_the_computer_ends_every_game(program):
    """It uses only the steps that all have seen."""
    for seed in range(12):
        game, dice = begun(program, seed, computer=True), random.Random(seed)
        for _ in range(4000):
            if game.state == OVER:
                break
            game.update(0.2)
            if game.moving or game.who == game.computer:
                continue
            if game.state == BACK:
                game.press(game.starts[game.who])
            elif game.state == TURN:
                game.press(dice.choice([game.guess(), follow(game)])
                           if game.at[game.who] in game.path
                           else game.guess())
        assert game.state == OVER


def test_the_computer_does_not_look_at_the_path():
    class Secret(list):
        def __getitem__(self, _): raise AssertionError("it looked")
        def index(self, _): raise AssertionError("it looked")
    game = begun(2, 4, computer=True)
    game.who, game.path, game.alleys = RED, Secret(), None
    for _ in range(50):
        assert game.guess() in beside(game.at[RED])


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "original")
    return app


ARROWS = {-5: pygame.K_UP, 5: pygame.K_DOWN, 1: pygame.K_RIGHT,
          -1: pygame.K_LEFT}


def arrow(app, square):
    app.key(ARROWS[square - app.game.at[app.game.who]])


def test_a_whole_game_by_ear(app):
    app.start_play("Hidden path alone", 4)
    run_for(app, 1)
    assert f"Start: {app.game.path[0]}. Press Space." in app.spoken[-1]
    app.key(pygame.K_SPACE)
    run_for(app, 1)
    assert f"Finish: {app.game.path[-1]}" in app.spoken[-1]
    app.key(pygame.K_SPACE)
    run_for(app, 2)
    assert heard(app, "green_song") and heard(app, "tick_tock")
    assert f"Go on from {app.game.path[0]}." in app.spoken[-1]
    arrow(app, bad(app.game))
    assert heard(app, "raspberry")
    run_for(app, 2)
    assert app.spoken[-1].startswith("Not ")
    while app.game.state != OVER:
        arrow(app, follow(app.game))
        run_for(app, 2)
    assert "You found the way with 1 mistake." in app.spoken[-1]
    assert app.records["solitaire"] == 1


def test_the_picture_and_the_words_hide_the_path(app):
    """Two games that look alike up to now give the same picture."""
    app.start_play("Hidden path, two players", 4)
    app.key(pygame.K_SPACE), app.key(pygame.K_SPACE)
    run_for(app, 2)
    app.draw()
    before = pygame.image.tobytes(app.screen, "RGB")
    words = [app.now.where_text(), app.now.time_text()]
    app.game.path[1:-1] = [99] * len(app.game.path[1:-1])
    app.drawn = None
    app.draw()
    assert pygame.image.tobytes(app.screen, "RGB") == before
    assert words == [app.now.where_text(), app.now.time_text()]


def test_tried_squares_are_told_only_with_the_option(app):
    app.set_option("Time for a move", "no limit")
    app.start_play("Hidden path alone", 4)
    app.key(pygame.K_SPACE), app.key(pygame.K_SPACE)
    run_for(app, 2)
    wrong = bad(app.game)
    arrow(app, wrong)
    run_for(app, 2)
    assert "Wrong" not in app.now.where_text()
    app.set_option("Show tried squares", "on")
    assert f"Wrong: {wrong}." in app.now.where_text()


def test_the_squares_can_be_clicked(app):
    app.start_play("Hidden path alone", 4)
    app.draw()
    square = app.game.path[0]
    box = next(b for b, key in app.panel.hot if key == 5_000_000 + square)
    area = app.picture_area()
    app.click((area.x + box.centerx * area.w // 1200,
               area.y + box.centery * area.h // 900))
    assert app.game.placed == 1
