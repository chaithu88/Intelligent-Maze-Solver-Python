"""Random maze generation using Kruskal's algorithm and Disjoint Set Union."""
import random
from config import EMPTY, WALL


class DisjointSet:
    def __init__(self, items):
        self.parent = {item: item for item in items}
        self.rank = {item: 0 for item in items}

    def find(self, item):
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])  # path compression
        return self.parent[item]

    def union(self, a, b):
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        # Union by rank keeps the tree shallow.
        if self.rank[root_a] < self.rank[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        if self.rank[root_a] == self.rank[root_b]:
            self.rank[root_a] += 1
        return True


def generate_kruskal_maze(rows, cols, seed=None):
    """Return a grid with a perfect maze carved into it.

    Rooms are placed at odd row/column coordinates. Kruskal's algorithm
    removes walls only when doing so joins two previously separate sets.
    """
    rng = random.Random(seed)
    grid = [[WALL for _ in range(cols)] for _ in range(rows)]
    rooms = [(r, c) for r in range(1, rows - 1, 2)
             for c in range(1, cols - 1, 2)]

    if not rooms:
        return grid

    for r, c in rooms:
        grid[r][c] = EMPTY

    dsu = DisjointSet(rooms)
    walls = []
    for r, c in rooms:
        # Only right and down edges are needed; each connection is listed once.
        if c + 2 < cols - 1:
            walls.append(((r, c), (r, c + 2), (r, c + 1)))
        if r + 2 < rows - 1:
            walls.append(((r, c), (r + 2, c), (r + 1, c)))

    rng.shuffle(walls)
    for room_a, room_b, wall in walls:
        if dsu.union(room_a, room_b):
            wr, wc = wall
            grid[wr][wc] = EMPTY

    return grid
