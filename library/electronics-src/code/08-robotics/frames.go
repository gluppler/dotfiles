// Points between frames in two dimensions: rotation, homogeneous transforms, chains of them,
// the inverse as a transpose, and why the order of transforms matters.
package main

import (
	"fmt"
	"math"
)

type mat3 [3][3]float64

var pi = math.Pi

// tidy shows a rounding remainder such as -1e-16, where the answer is zero, as zero.
func tidy(x float64) float64 {
	if math.Abs(x) < 1e-9 {
		return 0
	}
	return x
}

// transform is the homogeneous transform of a frame turned by degrees and moved by (tx, ty).
func transform(degrees, tx, ty float64) mat3 {
	a := degrees * pi / 180
	c, s := math.Cos(a), math.Sin(a)
	return mat3{{c, -s, tx}, {s, c, ty}, {0, 0, 1}}
}

func multiply(a, b mat3) mat3 {
	var out mat3
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			total := 0.0
			for k := 0; k < 3; k++ {
				total += a[i][k] * b[k][j]
			}
			out[i][j] = total
		}
	}
	return out
}

// apply gives [x0, y0, 1] = T [x1, y1, 1].
func apply(t mat3, x, y float64) (float64, float64) {
	return t[0][0]*x + t[0][1]*y + t[0][2], t[1][0]*x + t[1][1]*y + t[1][2]
}

// inverse uses R^-1 = R^T, and undoes the move in the turned frame: -R^T t.
func inverse(t mat3) mat3 {
	tx, ty := t[0][2], t[1][2]
	return mat3{
		{t[0][0], t[1][0], -(t[0][0]*tx + t[1][0]*ty)},
		{t[0][1], t[1][1], -(t[0][1]*tx + t[1][1]*ty)},
		{0, 0, 1},
	}
}

func show(name string, t mat3) {
	fmt.Println(name)
	for _, row := range t {
		fmt.Printf("  [%8.4f %8.4f %8.4f]\n", tidy(row[0]), tidy(row[1]), tidy(row[2]))
	}
}

func main() {
	for _, degrees := range []int{0, 30, 60, 90} {
		x, y := apply(transform(float64(degrees), 6, 2), 3, 1)
		fmt.Printf("body frame at (6, 2) turned %2d degrees: body point (3, 1) is world (%.4f, %.4f)\n", degrees,
			tidy(x), tidy(y))
	}
	t01 := transform(90, 4, 0)  // frame 1 in the world: turned 90 degrees, at (4, 0)
	t12 := transform(-45, 2, 0) // frame 2 in frame 1: turned -45 degrees, 2 along frame 1's x axis
	t02 := multiply(t01, t12)
	show("0T2 = 0T1 1T2:", t02)
	x, y := apply(t02, 1, 0)
	fmt.Printf("frame 2's point (1, 0) in the world: (%.4f, %.4f)\n", tidy(x), tidy(y))
	bx, by := apply(inverse(t02), x, y)
	fmt.Printf("and back through the inverse: (%.4f, %.4f)\n", tidy(bx), tidy(by))
	show("T T^-1:", multiply(t02, inverse(t02)))
	turn, move := transform(90, 0, 0), transform(0, 2, 0)
	x1, y1 := apply(multiply(move, turn), 1, 0)
	x2, y2 := apply(multiply(turn, move), 1, 0)
	fmt.Printf("(1, 0) turned 90 degrees, then moved 2 along x: (%.4f, %.4f)\n", tidy(x1), tidy(y1))
	fmt.Printf("(1, 0) moved 2 along x, then turned 90 degrees: (%.4f, %.4f)\n", tidy(x2), tidy(y2))
}
