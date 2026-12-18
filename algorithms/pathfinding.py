"""Pathfinding algorithms used by the Maze Solver.

Each function returns (visited_order, path). A path is a list of
(row, column) coordinates from source to target. If no route exists,
path is an empty list.
"""
from collections import deque
from heapq import heappush, heappop
from itertools import count
from math import inf
from config import DIRECTIONS, WALL


def neighbors(grid, node):
    rows, cols = len(grid), len(grid[0])
    r, c = node
    for dr, dc in DIRECTIONS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != WALL:
            yield (nr, nc)


def reconstruct_path(parent, target):
    if target not in parent:
        return []
    path = [target]
    while path[-1] in parent and parent[path[-1]] is not None:
        path.append(parent[path[-1]])
    path.reverse()
    return path


def bfs(grid, source, target):
    queue = deque([source])
    parent = {source: None}
    visited_order = []
    while queue:
        current = queue.popleft()
        visited_order.append(current)
        if current == target:
            break
        for nxt in neighbors(grid, current):
            if nxt not in parent:
                parent[nxt] = current
                queue.append(nxt)
    return visited_order, reconstruct_path(parent, target)


def dfs(grid, source, target):
    stack = [source]
    parent = {source: None}
    visited_order = []
    while stack:
        current = stack.pop()
        visited_order.append(current)
        if current == target:
            break
        # Reverse to make the visual order predictable (up/down/left/right).
        for nxt in reversed(list(neighbors(grid, current))):
            if nxt not in parent:
                parent[nxt] = current
                stack.append(nxt)
    return visited_order, reconstruct_path(parent, target)


def dijkstra(grid, source, target):
    serial = count()
    heap = [(0, next(serial), source)]
    distance = {source: 0}
    parent = {source: None}
    visited = set()
    visited_order = []
    while heap:
        cost, _, current = heappop(heap)
        if current in visited:
            continue
        visited.add(current)
        visited_order.append(current)
        if current == target:
            break
        for nxt in neighbors(grid, current):
            new_cost = cost + 1
            if new_cost < distance.get(nxt, inf):
                distance[nxt] = new_cost
                parent[nxt] = current
                heappush(heap, (new_cost, next(serial), nxt))
    return visited_order, reconstruct_path(parent, target)


def heuristic(a, b):
    """Manhattan distance for four-direction movement."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, source, target):
    serial = count()
    heap = [(heuristic(source, target), next(serial), 0, source)]
    g_score = {source: 0}
    parent = {source: None}
    closed = set()
    visited_order = []
    while heap:
        _, _, current_g, current = heappop(heap)
        if current in closed or current_g != g_score.get(current):
            continue
        closed.add(current)
        visited_order.append(current)
        if current == target:
            break
        for nxt in neighbors(grid, current):
            tentative = current_g + 1
            if tentative < g_score.get(nxt, inf):
                g_score[nxt] = tentative
                parent[nxt] = current
                heappush(heap, (tentative + heuristic(nxt, target),
                                next(serial), tentative, nxt))
    return visited_order, reconstruct_path(parent, target)


def greedy_best_first(grid, source, target):
    serial = count()
    heap = [(heuristic(source, target), next(serial), source)]
    parent = {source: None}
    visited = set()
    visited_order = []
    while heap:
        _, _, current = heappop(heap)
        if current in visited:
            continue
        visited.add(current)
        visited_order.append(current)
        if current == target:
            break
        for nxt in neighbors(grid, current):
            if nxt not in visited and nxt not in parent:
                parent[nxt] = current
                heappush(heap, (heuristic(nxt, target), next(serial), nxt))
    return visited_order, reconstruct_path(parent, target)


def bidirectional_bfs(grid, source, target):
    if source == target:
        return [source], [source]

    q_start, q_target = deque([source]), deque([target])
    parent_start, parent_target = {source: None}, {target: None}
    visited_order = []
    meeting = None

    while q_start and q_target and meeting is None:
        # Expand one complete layer from the source side.
        for _ in range(len(q_start)):
            current = q_start.popleft()
            visited_order.append(current)
            if current in parent_target:
                meeting = current
                break
            for nxt in neighbors(grid, current):
                if nxt not in parent_start:
                    parent_start[nxt] = current
                    q_start.append(nxt)
                    if nxt in parent_target:
                        meeting = nxt
                        break
            if meeting is not None:
                break

        if meeting is not None:
            break

        # Expand one complete layer from the target side.
        for _ in range(len(q_target)):
            current = q_target.popleft()
            visited_order.append(current)
            if current in parent_start:
                meeting = current
                break
            for nxt in neighbors(grid, current):
                if nxt not in parent_target:
                    parent_target[nxt] = current
                    q_target.append(nxt)
                    if nxt in parent_start:
                        meeting = nxt
                        break
            if meeting is not None:
                break

    if meeting is None:
        return visited_order, []

    left = []
    node = meeting
    while node is not None:
        left.append(node)
        node = parent_start.get(node)
    left.reverse()

    right = []
    node = parent_target.get(meeting)
    while node is not None:
        right.append(node)
        node = parent_target.get(node)

    return visited_order, left + right


ALGORITHMS = {
    "BFS": bfs,
    "DFS": dfs,
    "Dijkstra": dijkstra,
    "A*": astar,
    "Greedy Best-First": greedy_best_first,
    "Bidirectional BFS": bidirectional_bfs,
}
