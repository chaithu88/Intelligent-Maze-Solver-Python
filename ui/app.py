import copy
import time
import pygame
from config import *
from maze import generate_kruskal_maze
from algorithms.pathfinding import ALGORITHMS
from ui.widgets import Button


class MazeSolverApp:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("segoeui", 18)
        self.small = pygame.font.SysFont("segoeui", 14)
        self.title_font = pygame.font.SysFont("segoeui", 25, bold=True)
        self.rows, self.cols = GRID_ROWS, GRID_COLS
        self.grid = [[EMPTY for _ in range(self.cols)] for _ in range(self.rows)]
        self.source = (1, 1)
        self.target = (self.rows - 2, self.cols - 2)
        self.grid[self.source[0]][self.source[1]] = SOURCE
        self.grid[self.target[0]][self.target[1]] = TARGET
        self.mode = MODE_WALL
        self.algorithm = "BFS"
        self.delay = 0.012
        self.theme_dark = True
        self.mouse_down = False
        self.animation = []
        self.animation_index = 0
        self.animation_timer = 0.0
        self.animation_delay = self.delay
        self.final_path = []
        self.is_animating = False
        self.status = "Choose an algorithm and press Solve."
        self.stats = "No run yet."
        self.buttons = []
        self._create_buttons()

    @property
    def colors(self):
        return DARK_THEME if self.theme_dark else LIGHT_THEME

    def _create_buttons(self):
        x = WINDOW_WIDTH - SIDEBAR_WIDTH + 18
        w = SIDEBAR_WIDTH - 36
        y = 92
        self.buttons = []
        self.buttons.append(Button((x, y, w, 34), "Generate Random Maze", "generate", self.small)); y += 43
        self.buttons.append(Button((x, y, w, 34), "Solve Maze", "solve", self.small, True)); y += 48
        for name in ALGORITHMS:
            self.buttons.append(Button((x, y, w, 29), name, "algorithm:" + name, self.small,
                                       self.algorithm == name))
            y += 34
        y += 8
        for label, mode in [("Set Start", MODE_SOURCE), ("Set Target", MODE_TARGET),
                            ("Draw Walls", MODE_WALL), ("Erase Walls", MODE_ERASE)]:
            self.buttons.append(Button((x, y, w, 29), label, "mode:" + mode, self.small,
                                       self.mode == mode))
            y += 34
        y += 8
        self.buttons.append(Button((x, y, w, 30), "Clear Path", "clear_path", self.small)); y += 37
        self.buttons.append(Button((x, y, w, 30), "Clear All", "clear_all", self.small)); y += 37
        self.buttons.append(Button((x, y, w, 30), "Toggle Light / Dark", "theme", self.small))

    def _refresh_buttons(self):
        for button in self.buttons:
            button.active = (
                (button.action == "solve" and self.is_animating) or
                (button.action == "algorithm:" + self.algorithm) or
                (button.action == "mode:" + self.mode)
            )

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.mouse_down = True
            if self._handle_button_click(event.pos):
                return
            self._handle_grid_click(event.pos)
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.mouse_down = False
        elif event.type == pygame.MOUSEMOTION and self.mouse_down:
            self._handle_grid_click(event.pos)
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.solve()
            elif event.key == pygame.K_g:
                self.generate_maze()
            elif event.key == pygame.K_c:
                self.clear_all()
            elif event.key == pygame.K_ESCAPE:
                self.stop_animation()

    def _handle_button_click(self, pos):
        for button in self.buttons:
            if button.clicked(pos):
                action = button.action
                if action == "generate":
                    self.generate_maze()
                elif action == "solve":
                    self.solve()
                elif action.startswith("algorithm:"):
                    self.algorithm = action.split(":", 1)[1]
                    self._refresh_buttons()
                elif action.startswith("mode:"):
                    self.mode = action.split(":", 1)[1]
                    self._refresh_buttons()
                elif action == "clear_path":
                    self.clear_path()
                elif action == "clear_all":
                    self.clear_all()
                elif action == "theme":
                    self.theme_dark = not self.theme_dark
                return True
        return False

    def _cell_from_pos(self, pos):
        x, y = pos
        col = (x - GRID_LEFT) // (CELL_SIZE + GRID_GAP)
        row = (y - GRID_TOP) // (CELL_SIZE + GRID_GAP)
        if 0 <= row < self.rows and 0 <= col < self.cols:
            cell_x = GRID_LEFT + col * (CELL_SIZE + GRID_GAP)
            cell_y = GRID_TOP + row * (CELL_SIZE + GRID_GAP)
            if cell_x <= x < cell_x + CELL_SIZE and cell_y <= y < cell_y + CELL_SIZE:
                return int(row), int(col)
        return None

    def _handle_grid_click(self, pos):
        if self.is_animating:
            return
        cell = self._cell_from_pos(pos)
        if cell is None:
            return
        r, c = cell
        old = self.grid[r][c]
        if self.mode == MODE_SOURCE:
            if old == WALL or cell == self.target:
                return
            self.grid[self.source[0]][self.source[1]] = EMPTY
            self.source = cell
            self.grid[r][c] = SOURCE
        elif self.mode == MODE_TARGET:
            if old == WALL or cell == self.source:
                return
            self.grid[self.target[0]][self.target[1]] = EMPTY
            self.target = cell
            self.grid[r][c] = TARGET
        elif self.mode == MODE_WALL and cell not in (self.source, self.target):
            self.grid[r][c] = WALL
        elif self.mode == MODE_ERASE and cell not in (self.source, self.target):
            self.grid[r][c] = EMPTY
        self.clear_path(keep_status=True)

    def clear_path(self, keep_status=False):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] in (VISITED, VISITING, VISITED_B, VISITING_B, PATH):
                    self.grid[r][c] = EMPTY
        self.grid[self.source[0]][self.source[1]] = SOURCE
        self.grid[self.target[0]][self.target[1]] = TARGET
        self.animation = []
        self.animation_index = 0
        self.final_path = []
        self.is_animating = False
        if not keep_status:
            self.status = "Path cleared."
            self.stats = "No run yet."

    def clear_all(self):
        self.stop_animation()
        self.grid = [[EMPTY for _ in range(self.cols)] for _ in range(self.rows)]
        self.source, self.target = (1, 1), (self.rows - 2, self.cols - 2)
        self.grid[self.source[0]][self.source[1]] = SOURCE
        self.grid[self.target[0]][self.target[1]] = TARGET
        self.status = "Empty grid created."
        self.stats = "No run yet."

    def stop_animation(self):
        self.is_animating = False
        self.animation = []
        self.animation_index = 0

    def generate_maze(self):
        self.stop_animation()
        self.clear_path(keep_status=True)
        self.grid = generate_kruskal_maze(self.rows, self.cols)
        # Keep start and target cells open.
        self.grid[self.source[0]][self.source[1]] = SOURCE
        self.grid[self.target[0]][self.target[1]] = TARGET
        self.status = "Maze generated using Kruskal's algorithm."
        self.stats = "Ready to solve."

    def solve(self):
        if self.is_animating:
            return
        self.clear_path(keep_status=True)
        snapshot = copy.deepcopy(self.grid)
        started = time.perf_counter()
        visited, path = ALGORITHMS[self.algorithm](snapshot, self.source, self.target)
        elapsed = (time.perf_counter() - started) * 1000
        self.final_path = path
        self.animation = [(node, VISITED) for node in visited
                          if node not in (self.source, self.target)]
        self.animation += [(node, PATH) for node in path
                           if node not in (self.source, self.target)]
        self.animation_index = 0
        self.animation_timer = 0.0
        self.is_animating = bool(self.animation)
        self.stats = (f"Explored: {len(visited)}   |   "
                      f"Path length: {max(0, len(path)-1)}   |   "
                      f"Search time: {elapsed:.3f} ms")
        self.status = (f"{self.algorithm} found a path!" if path
                       else f"{self.algorithm} could not reach the target.")
        if not self.animation:
            self.is_animating = False

    def update(self, dt):
        if not self.is_animating:
            return
        self.animation_timer += dt
        while self.animation_timer >= self.animation_delay and self.animation_index < len(self.animation):
            self.animation_timer -= self.animation_delay
            (r, c), cell_type = self.animation[self.animation_index]
            self.grid[r][c] = cell_type
            self.animation_index += 1
        if self.animation_index >= len(self.animation):
            self.is_animating = False
            self.grid[self.source[0]][self.source[1]] = SOURCE
            self.grid[self.target[0]][self.target[1]] = TARGET

    def draw(self):
        colors = self.colors
        self.screen.fill(colors["background"])
        title = self.title_font.render("INTELLIGENT MAZE SOLVER", True, colors["text"])
        self.screen.blit(title, (GRID_LEFT, 22))
        subtitle = self.small.render("Pathfinding visualizer | Python + Pygame", True, colors["muted"])
        self.screen.blit(subtitle, (GRID_LEFT + 2, 51))

        grid_rect = pygame.Rect(GRID_LEFT - 8, GRID_TOP - 8,
                                self.cols * (CELL_SIZE + GRID_GAP) + 8,
                                self.rows * (CELL_SIZE + GRID_GAP) + 8)
        pygame.draw.rect(self.screen, colors["panel"], grid_rect, border_radius=10)

        cell_colors = {
            EMPTY: colors["empty"], WALL: colors["wall"], SOURCE: colors["source"],
            TARGET: colors["target"], VISITED: colors["visited"],
            VISITING: colors["visiting"], PATH: colors["path"],
            VISITED_B: colors["visited_b"], VISITING_B: colors["visiting_b"]
        }
        for r in range(self.rows):
            for c in range(self.cols):
                x = GRID_LEFT + c * (CELL_SIZE + GRID_GAP)
                y = GRID_TOP + r * (CELL_SIZE + GRID_GAP)
                rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(self.screen, cell_colors[self.grid[r][c]], rect, border_radius=3)

        panel_x = WINDOW_WIDTH - SIDEBAR_WIDTH
        pygame.draw.rect(self.screen, colors["panel"], (panel_x, 0, SIDEBAR_WIDTH, WINDOW_HEIGHT))
        label = self.font.render("CONTROLS", True, colors["text"])
        self.screen.blit(label, (panel_x + 18, 25))
        mouse_pos = pygame.mouse.get_pos()
        self._refresh_buttons()
        for button in self.buttons:
            button.draw(self.screen, colors, mouse_pos)

        status_y = WINDOW_HEIGHT - 96
        status = self.small.render(self.status[:42], True, colors["text"])
        self.screen.blit(status, (panel_x + 18, status_y))
        stats = self.small.render(self.stats[:44], True, colors["muted"])
        self.screen.blit(stats, (panel_x + 18, status_y + 24))

        legend_y = WINDOW_HEIGHT - 65
        legend_items = [
            ("Start", colors["source"]), ("Target", colors["target"]),
            ("Visited", colors["visited"]), ("Path", colors["path"]),
            ("Wall", colors["wall"])
        ]
        for i, (name, color) in enumerate(legend_items):
            x = GRID_LEFT + i * 112
            pygame.draw.rect(self.screen, color, (x, legend_y, 13, 13), border_radius=2)
            text = self.small.render(name, True, colors["muted"])
            self.screen.blit(text, (x + 18, legend_y - 2))

        hint = self.small.render("Shortcuts: SPACE = solve | G = generate | C = clear | ESC = stop",
                                 True, colors["muted"])
        self.screen.blit(hint, (GRID_LEFT, WINDOW_HEIGHT - 25))
