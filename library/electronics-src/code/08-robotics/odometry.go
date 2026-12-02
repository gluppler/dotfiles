// Differential drive: wheel speeds to speed, turn rate and turning radius; then odometry
// from encoder counts against the exact path, and the drift from a track width 2% wrong.
package main

import (
	"fmt"
	"math"
)

var (
	pi       = math.Pi
	track    = 0.15             // m between the wheels
	perCount = pi * 0.065 / 360 // m per encoder count: a 65 mm wheel, 360 counts a turn
)

// odometry runs ten counts a period on each wheel for 50 periods, then 8 left and 12 right for 100.
func odometry(track float64) (x, y, theta float64) {
	for _, s := range [][3]int{{10, 10, 50}, {8, 12, 100}} {
		for n := 0; n < s[2]; n++ {
			dl, dr := float64(s[0])*perCount, float64(s[1])*perCount
			ds, dtheta := (dr+dl)/2, (dr-dl)/track
			x += ds * math.Cos(theta+dtheta/2) // along the average heading
			y += ds * math.Sin(theta+dtheta/2)
			theta += dtheta
		}
	}
	return
}

func main() {
	for _, s := range [][2]float64{{0.2, 0.2}, {0.1, 0.2}, {0.15, 0.25}, {-0.1, 0.1}} {
		vl, vr := s[0], s[1]
		v, w := (vr+vl)/2, (vr-vl)/track
		fmt.Printf("v_l %5.2f, v_r %5.2f m/s: v = %.3f m/s, omega = %.3f rad/s", vl, vr, v, w)
		if vr == vl {
			fmt.Println(", straight on")
		} else {
			fmt.Printf(", R = %.3f m\n", track/2*(vr+vl)/(vr-vl))
		}
	}
	x, y, theta := odometry(track)
	fmt.Printf("odometry:  x %.4f m, y %.4f m, heading %.3f degrees\n", x, y, theta*180/pi)
	// The exact path: 500 counts straight, then an arc of radius R through 400 counts' difference.
	start := 500 * perCount
	radius := track / 2 * (12 + 8) / (12 - 8)
	turned := 100 * (12 - 8) * perCount / track
	ex, ey := start+radius*math.Sin(turned), radius*(1-math.Cos(turned))
	fmt.Printf("exact arc: x %.4f m, y %.4f m, heading %.3f degrees\n", ex, ey, turned*180/pi)
	fmt.Printf("odometry is off by %.4f mm\n", 1000*math.Sqrt((x-ex)*(x-ex)+(y-ey)*(y-ey)))
	wx, wy, wtheta := odometry(track * 1.02)
	fmt.Printf("with the track width taken 2%% too wide: heading %.3f degrees, off by %.1f mm\n", wtheta*180/pi,
		1000*math.Sqrt((wx-ex)*(wx-ex)+(wy-ey)*(wy-ey)))
}
