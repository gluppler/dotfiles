// Tilt from an IMU at 100 Hz: an accelerometer alone, a gyro alone, and the two fused by a
// complementary filter, on simulated readings with noise and a gyro bias.
package main

import (
	"fmt"
	"math"
)

var (
	pi                     = math.Pi
	dt, alpha, bias        = 0.01, 0.98, 1.5 // s, the filter weight, and the gyro's bias in degrees/s
	seed            uint64 = 11
)

func uniform() float64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return float64(seed) / 2147483648
}

// noise is roughly normal, with a standard deviation of 1: three uniform numbers added.
func noise() float64 {
	total := uniform()
	total += uniform()
	total += uniform()
	return (total - 1.5) * 2
}

func ease(t, a, b float64) float64 {
	u := math.Min(math.Max((t-a)/(b-a), 0), 1)
	return u * u * (3 - 2*u)
}

// tilt is the true tilt in degrees: up to 30, over to -20 and back to level.
func tilt(t float64) float64 {
	return 30*ease(t, 1, 2.5) - 50*ease(t, 5, 6.5) + 20*ease(t, 8, 9.5)
}

func main() {
	gyro, fused, sqAccel, sqFused := 0.0, 0.0, 0.0, 0.0
	fmt.Println("   t  actual  accel   gyro  fused  (degrees)")
	for n := 0; n <= 1000; n++ {
		t := float64(n) * dt
		actual := tilt(t)
		rate := (tilt(t+dt)-actual)/dt + bias + 0.5*noise() // degrees/s
		ay := math.Sin(actual*pi/180) + 0.05*noise()        // gravity, in g, with vibration
		az := math.Cos(actual*pi/180) + 0.05*noise()
		accel := math.Atan2(ay, az) * 180 / pi
		gyro += rate * dt
		fused = alpha*(fused+rate*dt) + (1-alpha)*accel
		sqAccel += (accel - actual) * (accel - actual)
		sqFused += (fused - actual) * (fused - actual)
		if n%100 == 0 {
			fmt.Printf("%4.1f %7.2f %6.2f %6.2f %6.2f\n", t, actual, accel, gyro, fused)
		}
	}
	fmt.Printf("accelerometer alone: %.2f degrees RMS off; gyro alone: drifted %.2f degrees; fused: %.2f degrees RMS off\n",
		math.Sqrt(sqAccel/1001), gyro-tilt(10.0), math.Sqrt(sqFused/1001))
	fmt.Printf("tau = alpha dt / (1 - alpha) = %.3f s\n", alpha*dt/(1-alpha))
}
