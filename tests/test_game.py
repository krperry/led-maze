"""The mazes with walls."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from game import (KEYS, OPPOSITE, STUDY, TURN_STEPS, WALK, WAYS, Maze, Run)
from main import App
from players import OVER

SIZES = (5, 7, 9, 12)


@pytest.mark.parametrize("size", SIZES)
@pytest.mark.parametrize("loops", [0.0, 0.12, 0.3])
def test_all_cells_can_be_reached_and_passages_go_both_ways(size, loops):
    for seed in range(15):
        maze = Maze(size, random.Random(seed), loops)
        assert len(maze.reach(maze.start)) == size * size
        count = 0
        for cell in maze.cells:
            for way in maze.open[cell]:
                other = maze.beside(cell, way)
                assert OPPOSITE[way] in maze.open[other]
                count += 1
        walls = 2 * size * (size - 1) - (size * size - 1)
        assert count // 2 == size * size - 1 + round(walls * loops)
        assert maze.start[0] == 0 and maze.exit[0] == size - 1


def test_the_same_seed_gives_the_same_maze():
    one, two, other = (Run(7, seed, 0.1, doors=3) for seed in (5, 5, 6))
    assert (one.maze.open, one.doors, one.keys) == (
        two.maze.open, two.doors, two.keys)
    assert one.maze.open != other.maze.open


def way_of(maze, a, b):
    return next(d for d in WAYS if maze.beside(a, d) == b)


def test_the_shortest_way_to_the_exit():
    for seed in range(20):
        run = Run(9, seed, 0.2)
        way = run.maze.route(run.maze.start, run.maze.exit)
        for i, cell in enumerate(way):
            assert run.state == WALK
            assert run.go(way_of(run.maze, run.me.at, cell))
            assert run.me.moves == i + 1
        assert run.state == OVER and run.winner == 0 and not run.me.bumps
        assert not run.go("west")


def test_walls_and_edges_stop_you():
    run = Run(7, 3)
    for way in WAYS:
        if way not in run.maze.open[run.me.at]:
            at = run.me.at
            assert not run.go(way) and run.me.at == at
    assert run.me.moves == 0 and run.me.bumps >= 1


@pytest.mark.parametrize("size", SIZES)
def test_locked_mazes_can_always_be_solved(size):
    """Try every state of place and keys."""
    for seed in range(40):
        run = Run(size, seed, doors=3)
        assert len(run.keys) == len(set(run.doors.values()))
        start = run.maze.start, frozenset()
        seen, todo, solved = {start}, [start], False
        while todo and not solved:
            cell, mine = todo.pop()
            solved = cell == run.maze.exit
            for way in run.maze.open[cell]:
                door = run.doors.get((cell, way))
                if door is not None and door not in mine:
                    continue
                new = run.maze.beside(cell, way)
                key = run.keys.get(new)
                state = new, mine | ({key} if key is not None else set())
                if state not in seen:
                    seen.add(state)
                    todo.append(state)
        assert solved
        shut = [at for at in run.doors]
        assert run.maze.exit not in run.maze.reach(run.maze.start, shut)


def test_a_door_needs_its_key():
    run = Run(7, 2, doors=1)
    (cell, way), door = next(iter(run.doors.items()))
    run.me.at = cell
    assert not run.go(way) and ("locked", door) in run.events
    run.mine.add(door)
    assert run.go(way)


def test_hints_lead_out_of_every_maze():
    for seed in range(20):
        run = Run(9, seed, doors=3)
        for _ in range(400):
            if run.state == OVER:
                break
            assert run.go(run.hint())
        assert run.state == OVER


def test_treasures_and_oil():
    run = Run(7, 2, treasures=6)
    assert len(run.treasures) == 6 and run.oil == 147
    total = sum(run.treasures.values())
    worth = next(iter(run.treasures.items()))
    way = run.maze.route(run.me.at, worth[0])
    for cell in way:
        run.go(way_of(run.maze, run.me.at, cell))
    assert run.value + sum(run.treasures.values()) == total
    assert run.value >= worth[1] and run.oil == 147 - len(way)
    run.oil = 1
    run.go(next(w for w in run.maze.open[run.me.at] if run.maze.beside(
        run.me.at, w) != run.maze.exit))
    assert run.state == OVER and run.lost == "oil"


def test_only_seen_cells_are_known():
    run = Run(7, 2)
    assert set(run.view()) == {run.maze.start}
    way = min(run.maze.open[run.me.at])
    run.go(way)
    assert set(run.view()) == run.me.seen and len(run.me.seen) == 2
    study = Run(7, 2, study=True)
    assert len(study.view()) == 49 and not study.go(way)
    study.begin()
    assert len(study.view()) == 1


def test_the_race():
    run = Run(7, 2, 0.1, people=2, computer=True)
    assert run.walkers[0].at == run.walkers[1].at
    for _ in range(TURN_STEPS):
        assert run.who == 0
        run.go(min(run.maze.open[run.me.at]))
    assert run.who == 1 and not run.go("east")
    for _ in range(100):
        run.update(0.1)
        if run.who == 0:
            break
    assert run.who == 0
    assert len(run.view(0)) == len(run.walkers[0].seen)
    assert run.walkers[1].moves and len(run.view(1)) == len(
        run.walkers[1].seen)
    assert run.walkers[1].seen is not run.walkers[0].seen


def test_the_computer_uses_only_what_it_has_seen():
    """Cells that it does not know may change: it walks the same."""
    for seed in range(20):
        run = Run(9, seed, 0.1, people=2, computer=True)
        run.who = 1
        for _ in range(12):
            if run.state == OVER:
                break
            first = run.choose()
            kept = run.maze.open
            run.maze.open = {
                cell: set(ways) if cell in run.me.seen else set()
                for cell, ways in kept.items()}
            assert run.choose() == first
            run.maze.open = kept
            run.step()
            run.who = 1


def test_the_time_limit():
    run = Run(7, 2, limit=60)
    run.update(59.9)
    assert run.state == WALK
    run.update(0.2)
    assert run.state == OVER and run.lost == "time"
    assert ("time left", 10) in run.events


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "extended")
    return app


ARROWS = {"north": pygame.K_UP, "south": pygame.K_DOWN,
          "east": pygame.K_RIGHT, "west": pygame.K_LEFT}


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 1, 0.05)
    app.draw()
    for key in (pygame.K_SPACE, pygame.K_SPACE, *ARROWS.values()):
        app.key(key)
        run_for(app, 1.5, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game"


@pytest.mark.parametrize("line", ["Explore a maze", "Keys and doors",
                                  "Map first"])
def test_a_player_who_only_listens(app, line):
    """Walk with the rule 'keep the wall on your right', by the notes."""
    app.set_option("Ways around", "none")
    app.start_play(line, 11)
    app.key(pygame.K_RETURN) if line == "Map first" else None
    app.played.clear()
    app.key(pygame.K_SPACE)
    turn = ["north", "east", "south", "west"]
    facing = 1
    for _ in range(900):
        if app.game.state == OVER:
            break
        ways = [s for s in app.played if s[1] == "openings"][-1][2]
        for side in (1, 0, 3, 2):
            way = turn[(facing + side) % 4]
            if way in ways:
                before = app.game.me.at
                app.key(ARROWS[way])
                if app.game.me.at != before or app.game.state == OVER:
                    facing = turn.index(way)
                    break
        run_for(app, 0.1)
    assert app.game.state == OVER and app.game.winner == 0
    run_for(app, 2)
    assert "You are at the exit" in app.spoken[-1]
    kind = {"Explore a maze": "explore", "Keys and doors": "doors",
            "Map first": "map"}[line]
    assert app.records[kind] == app.game.me.moves + app.game.me.bumps


def test_the_picture_hides_unknown_cells(app):
    app.set_option("Exit", "hidden")
    app.start_play("Explore a maze", 5)
    maze = app.game.maze
    app.draw()
    before = pygame.image.tobytes(app.screen, "RGB")
    words = [app.now.where_text(), app.now.seen_text()]
    assert "exit" not in words[0]
    for cell in maze.cells:
        if cell != maze.start:
            maze.open[cell] = set(WAYS)
    maze.exit = 6, (maze.exit[1] + 1) % 7
    app.drawn = None
    app.draw()
    assert pygame.image.tobytes(app.screen, "RGB") == before
    assert words == [app.now.where_text(), app.now.seen_text()]


def test_the_map_tells_only_known_cells(app):
    app.start_play("Explore a maze", 5)
    at = app.game.me.at
    app.key(pygame.K_m)
    app.key(pygame.K_RIGHT)
    assert "not visited" in app.spoken[-1] and app.game.me.at == at
    app.key(pygame.K_LEFT)
    assert "Open: " in app.spoken[-1]
    app.key(pygame.K_m)
    assert app.now.cursor is None and "Map closed" in app.spoken[-1]
    app.draw()


def test_enter_on_the_map_where_nobody_has_been(app):
    app.start_play("Explore a maze", 5)
    app.key(pygame.K_m)
    app.key(pygame.K_RIGHT)
    assert "not visited" in app.spoken[-1]
    app.key(pygame.K_RETURN)
    assert "not visited" in app.spoken[-1] and len(app.spoken) > 2


def test_the_same_maze_again(app):
    app.start_play("Explore a maze", 5)
    seed, maze = app.now.seed, app.game.maze.open
    app.key(pygame.K_RIGHT), app.key(pygame.K_UP), app.key(pygame.K_DOWN)
    app.key(pygame.K_HOME)
    assert "again" in app.spoken[-1]
    app.key(pygame.K_HOME)
    assert app.now.seed == seed and app.game.maze.open == maze
    assert app.game.me.moves == app.game.me.bumps == 0


def test_a_hint_is_not_kept_as_a_record(app):
    app.start_play("Explore a maze", 5)
    while app.game.state != OVER:
        app.key(pygame.K_h)
        way = app.spoken[-1].split()[-1].strip(".")
        app.key(ARROWS[way])
    assert "explore" not in app.records


def test_the_maze_of_the_day_is_the_same(app):
    app.start_play("Maze of the day", 1)
    first = app.game.maze.open
    app.start_play("Maze of the day", 2)
    assert app.game.maze.open == first and len(first) == 81


def test_the_map_first(app):
    app.start_play("Map first", 5)
    run_for(app, 1)
    assert app.game.state == STUDY and "Look at the map" in app.spoken[-1]
    app.key(pygame.K_RIGHT)
    assert "Open" in app.spoken[-1]
    app.key(pygame.K_RETURN)
    assert app.game.state == WALK and len(app.game.view()) == 1


def test_words_for_doors(app):
    app.start_play("Keys and doors", 5)
    (cell, way), door = next(iter(app.game.doors.items()))
    app.game.me.seen.add(cell)
    app.game.me.at = cell
    assert f"{way} with the {KEYS[door]} door" in app.now.sides_text(cell)
    app.key(ARROWS[way])
    run_for(app, 1)
    assert f"needs the {KEYS[door]} key" in app.spoken[-1]


def test_the_last_step_of_a_turn_tells_its_openings(tmp_path):
    """It is the other player's turn then, who has not seen that cell."""
    for seed in range(12):
        app = make_app(tmp_path)
        app.start_play("Race", seed)
        app.count_in = 0
        game = app.game
        for _ in range(TURN_STEPS):
            way = max(game.maze.open[game.me.at], key=lambda each: (
                game.maze.beside(game.me.at, each) not in game.me.seen))
            app.now.game_key(getattr(pygame, {
                "north": "K_UP", "south": "K_DOWN", "west": "K_LEFT",
                "east": "K_RIGHT"}[way]))
        assert game.who == 1 or game.state == "over"
        if game.state != "over":
            openings = heard(app, "openings")
            assert len(openings) == TURN_STEPS
            assert set(openings[-1][2]) == game.maze.open[game.walkers[0].at]
            assert "No open side" not in app.message
