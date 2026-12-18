# Window and grid settings
WINDOW_WIDTH = 1120
WINDOW_HEIGHT = 760
SIDEBAR_WIDTH = 280
GRID_ROWS = 21
GRID_COLS = 31
CELL_SIZE = 22
GRID_GAP = 1
GRID_LEFT = 24
GRID_TOP = 82
FPS = 60

# Cell types
EMPTY = 0
WALL = 1
SOURCE = 2
TARGET = 3
VISITED = 4
PATH = 5
VISITING = 6
VISITED_B = 7
VISITING_B = 8

# Editing modes
MODE_SOURCE = "source"
MODE_TARGET = "target"
MODE_WALL = "wall"
MODE_ERASE = "erase"

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

DARK_THEME = {
    "background": (20, 25, 35),
    "panel": (31, 39, 53),
    "text": (235, 240, 248),
    "muted": (160, 174, 192),
    "grid": (60, 70, 88),
    "empty": (235, 240, 246),
    "wall": (45, 55, 72),
    "source": (30, 180, 105),
    "target": (225, 70, 75),
    "visited": (115, 185, 245),
    "visiting": (55, 130, 220),
    "path": (255, 205, 65),
    "visited_b": (190, 140, 245),
    "visiting_b": (145, 90, 220),
    "button": (55, 75, 105),
    "button_active": (35, 125, 180),
    "button_hover": (75, 100, 135),
}

LIGHT_THEME = {
    "background": (239, 243, 248),
    "panel": (255, 255, 255),
    "text": (35, 45, 60),
    "muted": (100, 112, 130),
    "grid": (205, 213, 224),
    "empty": (255, 255, 255),
    "wall": (55, 65, 80),
    "source": (30, 170, 95),
    "target": (220, 65, 70),
    "visited": (160, 210, 250),
    "visiting": (80, 155, 225),
    "path": (255, 205, 65),
    "visited_b": (210, 180, 245),
    "visiting_b": (160, 115, 220),
    "button": (220, 229, 240),
    "button_active": (75, 150, 205),
    "button_hover": (195, 210, 230),
}
