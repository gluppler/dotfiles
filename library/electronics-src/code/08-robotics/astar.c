/* A* and Dijkstra's algorithm on the grid in the figure: the path, its length, and how many
   cells each expands. With h = 0, A* is Dijkstra's algorithm. */
#include <stdio.h>
#include <stdlib.h>

#define W 21
#define H 13
static const char *MAP[H] = {
    ".....................", ".....................", "......#####..........", "..........#..........",
    "..........#....#.....", "..........#....#.....", "S.........#....#....G", "..........#....#.....",
    "..........#....#.....", "..........#..........", "......#####..........", ".....................",
    ".....................",
};

static void find(char c, int *px, int *py)
{
    for (int y = 0; y < H; y++)
        for (int x = 0; x < W; x++)
            if (MAP[y][x] == c) {
                *px = x;
                *py = y;
            }
}

/* The frontier, searched in full for its smallest (f, h, x, y): small enough here. */
static int frontier[4 * W * H][4], waiting;

static void push(int f, int h, int x, int y)
{
    int *e = frontier[waiting++];
    e[0] = f;
    e[1] = h;
    e[2] = x;
    e[3] = y;
}

static void pop(int *x, int *y)
{
    int best = 0;
    for (int k = 1; k < waiting; k++)
        for (int i = 0; i < 4; i++)
            if (frontier[k][i] != frontier[best][i]) {
                if (frontier[k][i] < frontier[best][i])
                    best = k;
                break;
            }
    *x = frontier[best][2];
    *y = frontier[best][3];
    for (int i = 0; i < 4; i++)
        frontier[best][i] = frontier[waiting - 1][i];
    waiting--;
}

/* Fills picture (+ expanded, * on the path); returns the path length, *expanded the cells expanded. */
static int search(int use_h, char picture[H][W + 1], int *expanded)
{
    int sx, sy, gx, gy;
    find('S', &sx, &sy);
    find('G', &gx, &gy);
    int cost[H][W], came[H][W][2], closed[H][W] = {{0}};
    for (int y = 0; y < H; y++)
        for (int x = 0; x < W; x++)
            cost[y][x] = 1000000;
    cost[sy][sx] = 0;
    /* h: Manhattan distance to the goal, or 0 for Dijkstra */
#define HEUR(x, y) (use_h ? abs((x) - gx) + abs((y) - gy) : 0)
    waiting = 0;
    push(HEUR(sx, sy), HEUR(sx, sy), sx, sy); /* the lowest f first, then the lowest h */
    *expanded = 0;
    while (waiting) {
        int x, y;
        pop(&x, &y);
        if (closed[y][x])
            continue; /* already expanded by a cheaper route */
        closed[y][x] = 1;
        ++*expanded;
        if (x == gx && y == gy)
            break;
        const int near[4][2] = {{x + 1, y}, {x - 1, y}, {x, y + 1}, {x, y - 1}};
        for (int k = 0; k < 4; k++) {
            int nx = near[k][0], ny = near[k][1];
            if (nx >= 0 && nx < W && ny >= 0 && ny < H && MAP[ny][nx] != '#' && cost[y][x] + 1 < cost[ny][nx]) {
                cost[ny][nx] = cost[y][x] + 1;
                came[ny][nx][0] = x;
                came[ny][nx][1] = y;
                push(cost[ny][nx] + HEUR(nx, ny), HEUR(nx, ny), nx, ny);
            }
        }
    }
    for (int y = 0; y < H; y++) {
        for (int x = 0; x < W; x++)
            picture[y][x] = closed[y][x] ? '+' : MAP[y][x];
        picture[y][W] = 0;
    }
    int x = came[gy][gx][0], y = came[gy][gx][1];
    while (x != sx || y != sy) {
        picture[y][x] = '*';
        int px = came[y][x][0];
        y = came[y][x][1];
        x = px;
    }
    picture[sy][sx] = 'S';
    picture[gy][gx] = 'G';
    return cost[gy][gx];
}

int main(void)
{
    char left[H][W + 1], right[H][W + 1];
    int dijkstra, astar;
    int length = search(0, left, &dijkstra);
    printf("Dijkstra (h = 0): path of %d steps, %d cells expanded\n", length, dijkstra);
    length = search(1, right, &astar);
    printf("A* (Manhattan):   path of %d steps, %d cells expanded\n", length, astar);
    for (int y = 0; y < H; y++)
        printf("%s   %s\n", left[y], right[y]);
    return 0;
}
