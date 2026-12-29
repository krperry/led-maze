# Testing

## Automatic tests

    uv run pytest

- `tests/test_classic.py`: the eight programs, the clock and the computer
- `tests/test_game.py`: making mazes, doors, treasures, the race and the map
- `tests/test_shell.py`, `tests/test_menu.py` and
  `tests/test_sound_switches.py`: menus, settings, speech, stopping, high
  scores and missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- Ways and passages that go in both directions, and that every cell can be
  reached
- The same maze from the same seed
- That every locked maze can be solved, by trying all states
- Mistakes, turns, blind alleys and the way back to the start
- That the picture and the words do not change when unknown cells change
- That the computer plays only from what was seen
- A pretended player who finds the exit from the notes alone

## Tests that need a person

None of these had been done when version 1.0.0 was made.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] A Monarch or another braille display
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured.
- The installer is not signed.
- Linux and macOS have not been tried.
