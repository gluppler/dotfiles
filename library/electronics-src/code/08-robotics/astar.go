// A* and Dijkstra's algorithm on the grid in the figure: the path, its length, and how many
// cells each expands. With h = 0, A* is Dijkstra's algorithm.
package main

import (
	"container/heap"
	"fmt"
)

var grid = []string{
	".....................",
	".....................",
	"......#####..........",
	"..........#..........",
	"..........#....#.....",
	"..........#....#.....",
	"S.........#....#....G",
	"..........#....#.....",
	"..........#....#.....",
	"..........#..........",
	"......#####..........",
	".....................",
	".....................",
}
var w, h = len(grid[0]), len(grid)

// frontier holds (f, h, x, y): the lowest f first, then the lowest h, then x, then y.
type frontier [][4]int

func (q frontier) Len() int { return len(q) }
func (q frontier) Less(i, j int) bool {
	for k := 0; k < 4; k++ {
		if q[i][k] != q[j][k] {
			return q[i][k] < q[j][k]
		}
	}
	return false
}
func (q frontier) Swap(i, j int) { q[i], q[j] = q[j], q[i] }
func (q *frontier) Push(e any)   { *q = append(*q, e.([4]int)) }
func (q *frontier) Pop() any     { e := (*q)[len(*q)-1]; *q = (*q)[:len(*q)-1]; return e }

func find(c byte) (int, int) {
	for y := 0; y < h; y++ {
		for x := 0; x < w; x++ {
			if grid[y][x] == c {
				return x, y
			}
		}
	}
	return -1, -1
}

func abs(x int) int {
	if x < 0 {
		return -x
	}
	return x
}

// search returns the path length, the cells expanded, and a picture: + expanded, * on the path.
func search(useH bool) (int, int, []string) {
	sx, sy := find('S')
	gx, gy := find('G')
	guess := func(x, y int) int { // Manhattan distance to the goal, or 0 for Dijkstra
		if useH {
			return abs(x-gx) + abs(y-gy)
		}
		return 0
	}
	cost, came, closed := make([]int, w*h), make([][2]int, w*h), make([]bool, w*h)
	for i := range cost {
		cost[i] = 1000000
	}
	cost[sy*w+sx] = 0
	q := &frontier{{guess(sx, sy), guess(sx, sy), sx, sy}}
	expanded := 0
	for q.Len() > 0 {
		e := heap.Pop(q).([4]int)
		x, y := e[2], e[3]
		if closed[y*w+x] {
			continue // already expanded by a cheaper route
		}
		closed[y*w+x] = true
		expanded++
		if x == gx && y == gy {
			break
		}
		for _, n := range [][2]int{{x + 1, y}, {x - 1, y}, {x, y + 1}, {x, y - 1}} {
			nx, ny := n[0], n[1]
			if nx >= 0 && nx < w && ny >= 0 && ny < h && grid[ny][nx] != '#' && cost[y*w+x]+1 < cost[ny*w+nx] {
				cost[ny*w+nx], came[ny*w+nx] = cost[y*w+x]+1, [2]int{x, y}
				heap.Push(q, [4]int{cost[ny*w+nx] + guess(nx, ny), guess(nx, ny), nx, ny})
			}
		}
	}
	picture := make([][]byte, h)
	for y := range picture {
		picture[y] = []byte(grid[y])
		for x := 0; x < w; x++ {
			if closed[y*w+x] {
				picture[y][x] = '+'
			}
		}
	}
	x, y := came[gy*w+gx][0], came[gy*w+gx][1]
	for x != sx || y != sy {
		picture[y][x] = '*'
		x, y = came[y*w+x][0], came[y*w+x][1]
	}
	picture[sy][sx], picture[gy][gx] = 'S', 'G'
	rows := []string{}
	for _, row := range picture {
		rows = append(rows, string(row))
	}
	return cost[gy*w+gx], expanded, rows
}

func main() {
	length, dijkstra, left := search(false)
	fmt.Printf("Dijkstra (h = 0): path of %d steps, %d cells expanded\n", length, dijkstra)
	length, astar, right := search(true)
	fmt.Printf("A* (Manhattan):   path of %d steps, %d cells expanded\n", length, astar)
	for y := 0; y < h; y++ {
		fmt.Printf("%s   %s\n", left[y], right[y])
	}
}
