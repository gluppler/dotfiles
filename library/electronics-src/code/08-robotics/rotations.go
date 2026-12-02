// Rotations in three dimensions: roll, pitch and yaw as matrices, the angles read back,
// gimbal lock, and quaternions: rotating a vector, chaining rotations, and slerp.
package main

import (
	"fmt"
	"math"
)

type mat3 [3][3]float64
type quat [4]float64 // w, x, y, z

var pi = math.Pi

// tidy shows a rounding remainder such as -1e-16, where the answer is zero, as zero.
func tidy(x float64) float64 {
	if math.Abs(x) < 1e-9 {
		return 0
	}
	return x
}

// axisMatrix is the basic rotation about axis 0 (x), 1 (y) or 2 (z).
func axisMatrix(axis int, degrees float64) mat3 {
	a := degrees * pi / 180
	c, s := math.Cos(a), math.Sin(a)
	switch axis {
	case 0:
		return mat3{{1, 0, 0}, {0, c, -s}, {0, s, c}}
	case 1:
		return mat3{{c, 0, s}, {0, 1, 0}, {-s, 0, c}}
	}
	return mat3{{c, -s, 0}, {s, c, 0}, {0, 0, 1}}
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

// attitude is R = Rz(yaw) Ry(pitch) Rx(roll), in degrees.
func attitude(roll, pitch, yaw float64) mat3 {
	return multiply(axisMatrix(2, yaw), multiply(axisMatrix(1, pitch), axisMatrix(0, roll)))
}

// difference is the largest difference between two matrices' entries.
func difference(a, b mat3) float64 {
	most := 0.0
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			most = math.Max(most, math.Abs(a[i][j]-b[i][j]))
		}
	}
	return most
}

// quaternion is q = (cos(theta/2), u sin(theta/2)) for a unit axis u.
func quaternion(u [3]float64, degrees float64) quat {
	half := degrees * pi / 180 / 2
	s := math.Sin(half)
	return quat{math.Cos(half), u[0] * s, u[1] * s, u[2] * s}
}

// qmul is (w1 w2 - v1 . v2, w1 v2 + w2 v1 + v1 x v2).
func qmul(a, b quat) quat {
	w1, x1, y1, z1 := a[0], a[1], a[2], a[3]
	w2, x2, y2, z2 := b[0], b[1], b[2], b[3]
	return quat{
		w1*w2 - x1*x2 - y1*y2 - z1*z2,
		w1*x2 + x1*w2 + y1*z2 - z1*y2,
		w1*y2 - x1*z2 + y1*w2 + z1*x2,
		w1*z2 + x1*y2 - y1*x2 + z1*w2,
	}
}

// rotate gives v' = q v q*, with v written as the quaternion (0, v).
func rotate(q quat, v [3]float64) [3]float64 {
	r := qmul(qmul(q, quat{0, v[0], v[1], v[2]}), quat{q[0], -q[1], -q[2], -q[3]})
	return [3]float64{r[1], r[2], r[3]}
}

// slerp goes along the sphere of unit quaternions, from a at t = 0 to b at t = 1.
func slerp(a, b quat, t float64) quat {
	angle := math.Acos(a[0]*b[0] + a[1]*b[1] + a[2]*b[2] + a[3]*b[3])
	wa, wb := math.Sin((1-t)*angle)/math.Sin(angle), math.Sin(t*angle)/math.Sin(angle)
	return quat{wa*a[0] + wb*b[0], wa*a[1] + wb*b[1], wa*a[2] + wb*b[2], wa*a[3] + wb*b[3]}
}

func main() {
	r := attitude(10, 20, 30)
	fmt.Println("R = Rz(30) Ry(20) Rx(10):")
	for _, row := range r {
		fmt.Printf("  [%8.4f %8.4f %8.4f]\n", tidy(row[0]), tidy(row[1]), tidy(row[2]))
	}
	roll := math.Atan2(r[2][1], r[2][2]) * 180 / pi
	pitch := math.Atan2(-r[2][0], math.Sqrt(r[0][0]*r[0][0]+r[1][0]*r[1][0])) * 180 / pi
	yaw := math.Atan2(r[1][0], r[0][0]) * 180 / pi
	fmt.Printf("angles read back from R: roll %.4f, pitch %.4f, yaw %.4f\n", roll, pitch, yaw)
	for _, p := range []int{80, 89, 90} {
		gap := difference(attitude(30, float64(p), 10), attitude(50, float64(p), 30))
		fmt.Printf("pitch %d: roll 30, yaw 10 and roll 50, yaw 30 differ by up to %.4f\n", p, gap)
	}
	fmt.Println("at pitch 90 only roll - yaw matters: a degree of freedom is lost, which is gimbal lock")
	qz := quaternion([3]float64{0, 0, 1}, 90)
	v := rotate(qz, [3]float64{1, 0, 0})
	fmt.Printf("q for 90 degrees about z: (%.4f, %.4f, %.4f, %.4f); q v q* turns (1, 0, 0) to (%.4f, %.4f, %.4f)\n",
		qz[0], qz[1], qz[2], qz[3], tidy(v[0]), tidy(v[1]), tidy(v[2]))
	qx := quaternion([3]float64{1, 0, 0}, 90)
	both := qmul(qx, qz) // first about z, then about x: the later rotation goes on the left
	v = rotate(both, [3]float64{1, 0, 0})
	m := multiply(axisMatrix(0, 90), axisMatrix(2, 90))
	fmt.Printf("90 about z, then 90 about x: qx qz gives (%.4f, %.4f, %.4f), Rx Rz gives (%.4f, %.4f, %.4f)\n",
		tidy(v[0]), tidy(v[1]), tidy(v[2]), tidy(m[0][0]), tidy(m[1][0]), tidy(m[2][0]))
	length := math.Sqrt(both[0]*both[0] + both[1]*both[1] + both[2]*both[2] + both[3]*both[3])
	fmt.Printf("qx qz = (%.4f, %.4f, %.4f, %.4f), length %.6f\n", both[0], both[1], both[2], both[3], length)
	for _, t := range []float64{0, 0.25, 0.5, 0.75, 1} {
		q := slerp(quat{1, 0, 0, 0}, qz, t)
		fmt.Printf("slerp to qz, t = %.2f: (%.4f, %.4f, %.4f, %.4f), %7.4f degrees about z\n", t, q[0], tidy(q[1]),
			tidy(q[2]), q[3], 2*math.Acos(q[0])*180/pi)
	}
}
