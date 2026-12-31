# LED Maze

Mazes for blind and sighted players. The original games play like Coleco's
Amaze-A-Tron of 1978: somewhere in 25 numbered squares there is a hidden way,
and you find it by trying, with a clock that ticks and a raspberry for each
mistake. All eight programs are here, for one or two players. You can play
them entirely by ear, and both kinds of player play the same game by the same
rules.

The extended games are mazes with walls: explore, find keys, hunt treasures,
learn a map, or race.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-maze/releases/latest) and run it. You
do not need Python or an administrator password. The installer is not signed,
so Windows may warn about it. If there is no release yet, run it from the
source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

These play like Coleco's Amaze-A-Tron of 1978. There are 25 squares, 1 to 5 in
the top row and 21 to 25 in the bottom row. The handheld hides a way from a
start square to a finish square, and you find it by trying.

First the display shows the start, and then the finish. Space puts your marker
there each time. Then a song tells whose turn it is: green or red.

After the song a clock ticks for ten seconds. Press an arrow to step to the
square beside you. If it is the next square of the way, your song plays again
and you go on. If not, or if you are late, you hear a raspberry and the turn
is over.

Both players look for the same way, so listen to the other one. The first at
the finish wins. Alone, you try to make few mistakes.

A blind alley is a square that seems right, but nothing goes on from there.
Step back to the square before it.

Back to start: after each mistake you go back to the start with Space, and
must remember the way.

Opposite start: red begins, and each player starts where the other one
finishes.

| Key | What it does |
|---|---|
| Arrow keys | Press the square beside you |
| Space or Enter | Place a marker, or go back to the start |
| W | Where you are, and the start and finish |
| T | The time that is left, and the mistakes |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original games

- **Hidden path, two players:** program 1: take turns, and the first at the
  finish wins
- **Blind alleys, two players:** program 2: some squares seem right and lead
  nowhere
- **Back to start, two players:** program 3: each mistake sends you back
- **Blind alleys and back to start, two players:** program 4: both together
- **Hidden path alone:** program 5
- **Back to start alone:** program 6
- **Opposite start, two players:** program 7: each starts where the other one
  finishes
- **Opposite and back to start, two players:** program 8

Options:

- **Time for a move:** 10 seconds; 30 seconds; no limit. At first 10 seconds.
  In the original: 10 seconds as in 1978, 30 seconds or no limit.
- **Red player:** a person; the computer. At first a person. In the original:
  a person, as in 1978, or the computer.
- **Show tried squares:** on or off. At first off. In the original: the
  picture and W tell which squares beside you were tried. The handheld could
  not do this.

### The extended games

- **Explore a maze:** walk to the exit, and only know the cells where you were
- **Keys and doors:** three doors, and three keys to find
- **Treasure hunt:** bring treasures out before the oil is gone
- **Map first:** learn the whole map, then walk without it
- **Race:** two players in one maze, and each knows only their own cells
- **Maze of the day:** the same maze for everybody on one day

Options:

- **Size:** 5; 7; 9; 12. At first 7. Cells on each side of the new mazes. Only
  7 without a time limit counts for the high scores.
- **Ways around:** none; some; many. At first some. More openings, so that
  there is more than one way.
- **Time limit:** none; 1 minute; 3 minutes; 5 minutes. At first none. For the
  new mazes.
- **Exit:** told; hidden. At first told. Told, or hidden until you find it.
- **Open sides:** words and notes; words; notes. At first words and notes. How
  you hear them: words, notes or both.
- **Other player:** the computer; a person. At first the computer. In the
  race: the computer or a person.
- **Computer speed:** slow; regular; fast. At first regular. How fast the
  computer moves.
- **Practice:** Small maze for practice.

## How to play the extended games

Here you walk through a maze with walls. North is up. Columns are letters from
west to east, and rows are numbers from north to south. You start at the west
side, and the exit is at the east side.

Arrow keys walk one cell. After each step you hear the open sides: one note
for each, always in the order north, east, south, west. North is the highest
note and south the lowest; east is higher than west. The words say the same.

You know only the cells where you have been, by ear and in the picture. Space
tells the open sides again, and which of them you have not walked yet.

M opens your map: now the arrows only look at cells that you know. M again
closes it. H gives a hint, but then the result is not kept. Home, pressed
twice, starts the same maze again.

Keys and doors: a door needs the key with the same name. You pick up keys by
walking there. There is always a way.

Treasure hunt: you have oil for a number of steps. Bring treasures to the exit
before it runs out. Farther ones are worth more.

Map first: you see the whole maze and look at it with the arrows as long as
you like. Enter hides it, and then you walk.

In the race both players walk through the same maze, but each one knows only
their own cells. A turn is four steps, or ends at a wall. The maze of the day
is the same for everybody.

| Key | What it does |
|---|---|
| Arrow keys | Walk one cell, or look around on the map |
| Space or Enter | The open sides |
| M | Your map, and back |
| W | Where you and the exit are |
| V | How many cells you have visited |
| T | Moves, bumps and time |
| H | A hint: one step of a good way |
| Home, twice | The same maze from the start |

## Practice

Practice is in Options, when Game type is extended.

- **Small maze for practice:** five by five cells

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original games

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Press the square beside you. |
| A | Place a marker, or go back to the start. |
| X | Where you are, and the start and finish. |
| Y | The time that is left, and the mistakes. |

### The mazes with walls

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Walk one cell, or look around on the map. |
| A | The open sides. |
| B | Your map, and back. |
| X | Where you and the exit are. |
| Y | How many cells you have visited. |
| Left bumper | Moves, bumps and time. |
| Right bumper | A hint: one step of a good way. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The same maze from the start. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Maze`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDMazeSetup-<version>.exe` with Inno Setup 6. If Inno Setup is
not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `classic.py`: the hidden way and the eight programs
- `game.py`: mazes with walls, doors, treasures and the race
- `handheld.py`: keys, words and sounds of the original
- `tables.py`: keys, words and sounds of the new mazes
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Maze is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Coleco, and contains no part
of its programs, manuals, recordings or artwork.
