// The Jacobian of a two-link arm: tip velocity from joint speeds, checked by moving the
// joints a little; joint torques from a force at the tip; the determinant near a singularity;
// and the same arm built from Denavit-Hartenberg transforms.
package main

import (
	"fmt"
	"math"
)

type mat4 [4][4]float64

var pi, l1, l2 = math.Pi, 1.0, 0.8 // link lengths, m

// tidy shows a rounding remainder such as -1e-16, where the answer is zero, as zero.
func tidy(x float64) float64 {
	if math.Abs(x) < 1e-9 {
		return 0
	}
	return x
}

func forward(t1, t2 float64) (float64, float64) {
	return l1*math.Cos(t1) + l2*math.Cos(t1+t2), l1*math.Sin(t1) + l2*math.Sin(t1+t2)
}

func jacobian(t1, t2 float64) [2][2]float64 {
	s1, c1, s12, c12 := math.Sin(t1), math.Cos(t1), math.Sin(t1+t2), math.Cos(t1+t2)
	return [2][2]float64{{-l1*s1 - l2*s12, -l2 * s12}, {l1*c1 + l2*c12, l2 * c12}}
}

// dh is one link's Denavit-Hartenberg transform.
func dh(theta, d, a, alpha float64) mat4 {
	ct, st, ca, sa := math.Cos(theta), math.Sin(theta), math.Cos(alpha), math.Sin(alpha)
	return mat4{{ct, -st * ca, st * sa, a * ct}, {st, ct * ca, -ct * sa, a * st}, {0, sa, ca, d}, {0, 0, 0, 1}}
}

func multiply(a, b mat4) mat4 {
	var out mat4
	for i := 0; i < 4; i++ {
		for j := 0; j < 4; j++ {
			total := 0.0
			for k := 0; k < 4; k++ {
				total += a[i][k] * b[k][j]
			}
			out[i][j] = total
		}
	}
	return out
}

func main() {
	t1, t2 := 30*pi/180, 60*pi/180
	j := jacobian(t1, t2)
	fmt.Printf("theta1 30, theta2 60 degrees: J = [[%.4f, %.4f], [%.4f, %.4f]]\n", tidy(j[0][0]), tidy(j[0][1]),
		tidy(j[1][0]), tidy(j[1][1]))
	w1, w2 := 0.5, -0.2 // joint speeds, rad/s
	vx, vy := j[0][0]*w1+j[0][1]*w2, j[1][0]*w1+j[1][1]*w2
	h := 0.0001 // seconds: move the joints this long either way and see where the tip goes
	ax, ay := forward(t1-w1*h, t2-w2*h)
	bx, by := forward(t1+w1*h, t2+w2*h)
	fmt.Printf("joints at 0.5 and -0.2 rad/s: J w = (%.4f, %.4f) m/s; moving the joints: (%.4f, %.4f) m/s\n", vx, vy,
		(bx-ax)/(2*h), (by-ay)/(2*h))
	fx, fy := 0.0, -10.0 // a load pulling the tip down
	fmt.Printf("10 N pulling the tip down: J^T F = (%.4f, %.4f) N m at the joints\n", tidy(j[0][0]*fx+j[1][0]*fy),
		tidy(j[0][1]*fx+j[1][1]*fy))
	for _, degrees := range []int{60, 10, 1, 0} {
		j := jacobian(t1, float64(degrees)*pi/180)
		det := j[0][0]*j[1][1] - j[0][1]*j[1][0]
		formula := l1 * l2 * math.Sin(float64(degrees)*pi/180)
		if math.Abs(det) < 1e-9 {
			fmt.Printf("theta2 %2d: det J = %.6f, l1 l2 sin(theta2) = %.6f: a singularity, the arm straight out\n",
				degrees, tidy(det), tidy(formula))
			continue
		}
		// Joint speeds for the tip to move at 0.1 m/s along x: w = J^-1 v.
		w1, w2 := j[1][1]*0.1/det, -j[1][0]*0.1/det
		fmt.Printf("theta2 %2d: det J = %.6f, l1 l2 sin(theta2) = %.6f; 0.1 m/s along x takes %8.4f and %8.4f rad/s\n",
			degrees, det, formula, tidy(w1), tidy(w2))
	}
	tip := multiply(dh(t1, 0, l1, 0), dh(t2, 0, l2, 0))
	x, y := forward(t1, t2)
	fmt.Printf("A1 A2 times the origin: (%.4f, %.4f, %.4f); forward kinematics: (%.4f, %.4f)\n", tip[0][3], tip[1][3],
		tidy(tip[2][3]), x, y)
}
