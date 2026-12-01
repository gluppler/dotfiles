// PID control of three lags in a row, the plant 1/(s + 1)^3, as the graph on this page:
// P, PI and PID gains, and the Ziegler-Nichols rule.
package main

import (
	"fmt"
	"math"
)

const steps = 2000

var dt = 0.01

// simulate returns the step response under PID control, at t = 0, dt, 2 dt and so on.
func simulate(kp, ki, kd float64) []float64 {
	low, high := -10.0, 10.0
	integral, last, started := 0.0, 0.0, false
	x := [3]float64{}
	ys := []float64{0}
	for n := 0; n < steps; n++ {
		e := 1.0 - x[2]
		// Differentiate the measurement, not the error: no kick when the setpoint jumps.
		rate := 0.0
		if started {
			rate = (x[2] - last) / dt
		}
		started, last = true, x[2]
		trial := integral + ki*e*dt
		u := kp*e + trial - kd*rate
		if low < u && u < high { // anti-windup: stop integrating while the output is pinned
			integral = trial
		}
		u = math.Max(low, math.Min(high, u))
		x[0] += (u - x[0]) * dt
		x[1] += (x[0] - x[1]) * dt
		x[2] += (x[1] - x[2]) * dt
		ys = append(ys, x[2])
	}
	return ys
}

func summary(name string, kp, ki, kd float64) float64 {
	ys := simulate(kp, ki, kd)
	steady, peak, rise, settle := ys[steps], ys[0], 0.0, 0.0
	for _, v := range ys {
		peak = math.Max(peak, v)
	}
	for i, v := range ys {
		if v >= 0.9*steady {
			rise = float64(i) * dt
			break
		}
	}
	for i := steps; i >= 0; i-- {
		if math.Abs(ys[i]-steady) > 0.02*steady {
			settle = float64(i) * dt
			break
		}
	}
	fmt.Printf("%-3s K_p %.2f, K_i %.2f, K_d %.2f: final %.3f, peak %.3f, 90%% at %5.2f s, within 2%% after %5.2f s\n",
		name, kp, ki, kd, steady, peak, rise, settle)
	return steady
}

func main() {
	steady := summary("P", 2.0, 0.0, 0.0)
	one := 1.0
	fmt.Printf("    e_ss = 1 / (1 + K_p P(0)) = %.3f, and 1 - final = %.3f\n", one/(one+2.0), 1-steady)
	summary("PI", 1.2, 0.5, 0.0)
	summary("PID", 3.0, 0.7, 2.5)
	pi, ku := math.Pi, 8.0
	tu := 2 * pi / math.Sqrt(3)
	kp, ti, td := 0.6*ku, tu/2, tu/8
	fmt.Printf("Ziegler-Nichols from K_u %.0f, T_u %.3f s: K_p %.2f, K_i %.3f, K_d %.3f\n", ku, tu, kp, kp/ti, kp*td)
	summary("Z-N", 4.8, 2.65, 2.18)
}
