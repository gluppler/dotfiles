// A two-link arm: forward kinematics, inverse kinematics with both elbow solutions,
// and each solution run forwards again to check it reaches the target.
package main

import (
	"fmt"
	"math"
)

var pi, l1, l2 = math.Pi, 1.0, 0.8 // link lengths, m

func forward(t1, t2 float64) (float64, float64) {
	return l1*math.Cos(t1) + l2*math.Cos(t1+t2), l1*math.Sin(t1) + l2*math.Sin(t1+t2)
}

// solve gives the joint angles in radians that put the tip at (x, y), and false if out of reach.
// elbow +1 bends the elbow below the line from base to tip, -1 above it.
func solve(x, y, elbow float64) (float64, float64, bool) {
	c := (x*x + y*y - l1*l1 - l2*l2) / (2 * l1 * l2)
	if math.Abs(c) > 1 {
		return 0, 0, false
	}
	t2 := math.Atan2(elbow*math.Sqrt(1-c*c), c)
	t1 := math.Atan2(y, x) - math.Atan2(l2*math.Sin(t2), l1+l2*math.Cos(t2))
	return t1, t2, true
}

func main() {
	x, y := forward(35*pi/180, 70*pi/180)
	fmt.Printf("forward: theta1 35, theta2 70 degrees put the tip at (%.4f, %.4f)\n", x, y)
	for _, target := range [][2]float64{{x, y}, {1.2, 0.6}, {0.3, -0.4}, {2.0, 0.5}} {
		x, y := target[0], target[1]
		for _, elbow := range []float64{1, -1} {
			t1, t2, ok := solve(x, y, elbow)
			if !ok {
				fmt.Printf("(%.4f, %.4f): out of reach, %.4f m away against l1 + l2 = %.1f m\n", x, y,
					math.Sqrt(x*x+y*y), l1+l2)
				break
			}
			fx, fy := forward(t1, t2)
			words := "up  "
			if elbow > 0 {
				words = "down"
			}
			fmt.Printf("(%.4f, %.4f) elbow %s: theta1 %9.4f, theta2 %9.4f degrees; forwards again: (%.4f, %.4f)\n",
				x, y, words, t1*180/pi, t2*180/pi, fx, fy)
		}
	}
}
