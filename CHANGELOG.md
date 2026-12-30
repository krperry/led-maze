# Changelog

The version is in `main.py` and `pyproject.toml`, and a test checks that they
match.

## Not released yet

- Works with a game controller, in the menus and in the games. The part Game
  controller in the help tells what each button does, and so does Controller
  buttons in the Help menu. The keyboard works as before.
- The controller vibrates with what happens in a game. Controller vibration,
  in Settings, turns that off.
- Enter on the map no longer ends the program at a cell that nobody has
  visited
- The last step of your turn in a race no longer ends the program at a cell
  that the other player has not visited

## 1.0.0, 29 December 2026

The first version. The automatic tests pass, but blind players have not tested
it yet, and their reports are very welcome.

- All eight programs of 1978, for one or two players
- New mazes from 5 by 5 to 12 by 12 cells
- Notes that tell the open sides, also with one ear
- A map of what you know, to read with the arrows
- Keys and doors, treasures, a race and a maze of the day
- Speech through JAWS, NVDA, other screen readers or Windows
- Practice, sound lessons and a sound quiz
- Open source under the MIT License
