"""A* and Dijkstra's algorithm on the grid in the figure: the path, its length, and how many
cells each expands. With h = 0, A* is Dijkstra's algorithm."""
import heapq

MAP = (
    '.....................',
    '.....................',
    '......#####..........',
    '..........#..........',
    '..........#....#.....',
    '..........#....#.....',
    'S.........#....#....G',
    '..........#....#.....',
    '..........#....#.....',
    '..........#..........',
    '......#####..........',
    '.....................',
    '.....................',
)
W, H = len(MAP[0]), len(MAP)


def find(c):
    for y in range(H):
        for x in range(W):
            if MAP[y][x] == c:
                return x, y


def search(use_h):
    """Returns the path length and a picture: + expanded, * on the path."""
    (sx, sy), (gx, gy) = find('S'), find('G')

    def h(x, y):  # Manhattan distance to the goal, or 0 for Dijkstra
        return abs(x - gx) + abs(y - gy) if use_h else 0
    cost = [[10 ** 6] * W for _ in range(H)]
    came = [[None] * W for _ in range(H)]
    closed = [[False] * W for _ in range(H)]
    cost[sy][sx] = 0
    frontier = [(h(sx, sy), h(sx, sy), sx, sy)]  # (f, h, x, y): the lowest f first, then the lowest h
    expanded = 0
    while frontier:
        _, _, x, y = heapq.heappop(frontier)
        if closed[y][x]:
            continue  # already expanded by a cheaper route
        closed[y][x] = True
        expanded += 1
        if (x, y) == (gx, gy):
            break
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < W and 0 <= ny < H and MAP[ny][nx] != '#' and cost[y][x] + 1 < cost[ny][nx]:
                cost[ny][nx], came[ny][nx] = cost[y][x] + 1, (x, y)
                heapq.heappush(frontier, (cost[ny][nx] + h(nx, ny), h(nx, ny), nx, ny))
    picture = [['+' if closed[y][x] else MAP[y][x] for x in range(W)] for y in range(H)]
    x, y = came[gy][gx]
    while (x, y) != (sx, sy):
        picture[y][x] = '*'
        x, y = came[y][x]
    picture[sy][sx], picture[gy][gx] = 'S', 'G'
    return cost[gy][gx], expanded, [''.join(row) for row in picture]


length, dijkstra, left = search(False)
print(f"Dijkstra (h = 0): path of {length} steps, {dijkstra} cells expanded")
length, astar, right = search(True)
print(f"A* (Manhattan):   path of {length} steps, {astar} cells expanded")
for y in range(H):
    print(f"{left[y]}   {right[y]}")
