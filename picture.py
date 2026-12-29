"""Draws LED Maze: the handheld of 1978, and the mazes with walls."""
import pygame

from classic import BACK, PLACE
from device import AMBER, CYAN, GREEN as GREEN_LIGHT, GREY, Device
from game import KEYS, STUDY
from handheld import SQUARE
from panel import BLACK, RED, WHITE, YELLOW
from players import OVER
from shell import plural

PLAYERS = ((40, 170, 80), (205, 45, 45))
KEY_COLORS = (AMBER, CYAN, (255, 120, 220))


class Board(Device):
    CASE, TRIM = (50, 34, 24), (240, 200, 120)

    # ---- the original ----------------------------------------------------
    def handheld(self, surface, game, tried) -> None:
        self.body(surface, (415, 134, 370, 542), (46, 40, 40), radius=24)
        marks = game.marks[:game.placed + (game.state == PLACE)]
        for square in range(1, 26):
            row, column = divmod(square - 1, 5)
            rect = pygame.Rect(436 + column * 67, 150 + row * 67, 60, 60)
            color, ink = (238, 232, 214), BLACK
            if square in marks[:game.placed]:    # the plastic markers
                index = marks.index(square)
                color, ink = PLAYERS[index ^ game.rules.opposite], WHITE
            self.key(surface, rect, "", SQUARE + square, color)
            self.text(surface, str(square), (rect.x + 17, rect.y + 16), 18,
                      WHITE if self.contrast else ink)
            if square in tried[0]:
                pygame.draw.circle(surface, GREEN_LIGHT, (
                    rect.right - 13, rect.y + 14), 6)
            elif square in tried[1]:
                for way in (-1, 1):
                    pygame.draw.line(surface, RED, (
                        rect.right - 13 - 6, rect.y + 14 - 6 * way), (
                        rect.right - 13 + 6, rect.y + 14 + 6 * way), 3)
            if game.placed == 2:         # the movers
                for who in range(game.rules.people):
                    if game.at[who] == square:
                        x = rect.x + 18 + who * 25
                        pygame.draw.circle(surface, PLAYERS[who],
                                           (x, rect.y + 42), 11)
                        pygame.draw.circle(surface, WHITE,
                                           (x, rect.y + 42), 11, 2)
        # lights, display and buttons
        pygame.draw.rect(surface, BLACK, (430, 494, 340, 52),
                         border_radius=6)
        turn = game.placed == 2 and game.state != OVER
        blink = game.ticks // 20 % 2 == 0
        for who, x, color in ((0, 470, GREEN_LIGHT), (1, 530, RED)):
            on = turn and game.who == who or game.winner == who and blink
            self.lamp(surface, (x, 520), on, color, 11)
        self.segments_at(surface, (700, 519), self.shown(game), 16, RED)
        for x, label, key in ((440, "GAME\nSTART", pygame.K_SPACE),
                              (540, "GAME\nSELECT", None)):
            self.key(surface, (x, 562, 74, 50), label, key,
                     (200, 60, 40) if key else GREY, WHITE, 14)
        self.text(surface, "ON", (742, 586), 16, WHITE)
        pygame.draw.rect(surface, BLACK, (680, 576, 46, 20))
        pygame.draw.rect(surface, WHITE, (704, 578, 20, 16))
        # the same beside it
        for who, x in ((0, 210), (1, 990)):
            if who < game.rules.people:
                self.text(surface, ("GREEN", "RED")[who], (x, 220), 32,
                          WHITE)
                pygame.draw.circle(surface, PLAYERS[who], (x, 275), 18)
                self.text(surface, plural(game.mistakes[who], "mistake"),
                          (x, 325), 22)
        if turn and game.limit and game.state != BACK:
            share = game.left / game.limit
            pygame.draw.rect(surface, GREY, (110, 400, 200, 16), 2)
            pygame.draw.rect(surface, YELLOW, (112, 402, round(
                196 * share), 12))

    @staticmethod
    def shown(game) -> str:
        """The program, or the start, or the finish, which blinks."""
        if game.state == PLACE:
            return f"{game.marks[game.placed]:>2}"
        if game.state == OVER:
            return f"P{game.number}"
        return "  "

    # ---- the mazes -------------------------------------------------------
    def maze(self, surface, game, cursor, who) -> None:
        maze, view = game.maze, game.view(who)
        size = 516 // maze.size
        left, top = 600 - size * maze.size // 2, 150
        wall = WHITE if self.contrast else (150, 160, 220)

        def center(cell):
            return (left + cell[0] * size + size // 2,
                    top + cell[1] * size + size // 2)
        for cell in maze.cells:
            box = pygame.Rect(left + cell[0] * size, top + cell[1] * size,
                              size, size)
            if cell not in view:         # all unknown cells look the same
                pygame.draw.rect(surface, (28, 26, 30), box.inflate(-6, -6))
                continue
            pygame.draw.rect(surface, BLACK if self.contrast
                             else (34, 44, 84), box)
        for cell in maze.cells:
            if cell not in view:
                continue
            x, y = left + cell[0] * size, top + cell[1] * size
            ends = {"north": ((x, y), (x + size, y)),
                    "south": ((x, y + size), (x + size, y + size)),
                    "west": ((x, y), (x, y + size)),
                    "east": ((x + size, y), (x + size, y + size))}
            for way, line in ends.items():
                door = game.doors.get((cell, way))
                if way not in view[cell]:
                    pygame.draw.line(surface, wall, *line, 5)
                elif door is not None and door not in game.mine:
                    pygame.draw.line(surface, KEY_COLORS[door], *line, 7)
                    self.mark(surface, door, ((line[0][0] + line[1][0]) // 2,
                                              (line[0][1] + line[1][1]) // 2),
                              size // 9)
        known = game.state in (STUDY, OVER)
        if game.told or known or maze.exit in view:
            self.text(surface, "EXIT", center(maze.exit), max(14, size // 4),
                      GREEN_LIGHT)
        if maze.start in view and game.me.at != maze.start:
            self.text(surface, "START", center(maze.start),
                      max(12, size // 5), GREY)
        if known:
            for cell, number in game.keys.items():
                self.mark(surface, number, center(cell), size // 5)
        self.light(surface, center(game.walkers[who].at), "dot", RED,
                   size // 5)
        if cursor:
            pygame.draw.rect(surface, YELLOW, (
                left + cursor[0] * size + 3, top + cursor[1] * size + 3,
                size - 6, size - 6), 5)
        for i in range(maze.size):
            self.text(surface, "ABCDEFGHIJKL"[i],
                      (left + i * size + size // 2, top - 10), 16)
            self.text(surface, str(i + 1),
                      (left - 16, top + i * size + size // 2), 16)
        self.beside_it(surface, game, who)

    def beside_it(self, surface, game, who) -> None:
        for i, (key, x, y) in enumerate((
                (pygame.K_UP, 160, 250), (pygame.K_LEFT, 90, 320),
                (pygame.K_RIGHT, 230, 320), (pygame.K_DOWN, 160, 390))):
            self.key(surface, (x - 30, y - 30, 60, 60), "NWES"[i], key)
        self.key(surface, (105, 480, 110, 50), "MAP", pygame.K_m, size=20)
        y = 220
        for number in sorted(game.mine):
            self.mark(surface, number, (980, y), 14)
            self.text(surface, f"{KEYS[number].upper()} KEY", (1070, y), 20)
            y += 50
        if len(game.walkers) == 2:
            self.text(surface, f"TURN: {game.who + 1}", (1030, 220), 28)

    def mark(self, surface, number, center, size) -> None:
        """The three keys have a shape and a colour."""
        shape = ("ring", "square", "diamond")[number]
        self.light(surface, center, shape, KEY_COLORS[number], size)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (50, 34, 24), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (100, 100, 824, 824), border_radius=50)
    lines = (((180, 180), (844, 180)), ((180, 180), (180, 600)),
             ((844, 180), (844, 844)), ((180, 844), (844, 844)),
             ((180, 720), (180, 844)), ((346, 180), (346, 430)),
             ((346, 600), (346, 720)), ((346, 600), (678, 600)),
             ((512, 346), (512, 600)), ((678, 346), (678, 720)),
             ((512, 720), (512, 844)))
    for a, b in lines:
        pygame.draw.line(big, (240, 200, 120), a, b, 34)
    pygame.draw.circle(big, RED, (264, 660), 60)
    pygame.draw.circle(big, GREEN_LIGHT, (764, 760), 50)
