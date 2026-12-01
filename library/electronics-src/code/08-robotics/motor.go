// A brushed DC motor from its constants: no-load speed, stall torque and current, the most
// power; then speed, current, power and efficiency across the load with friction, the
// best-efficiency point, and a gearbox.
package main

import (
	"fmt"
	"math"
)

func main() {
	pi := math.Pi
	v, r, k := 12.0, 2.0, 0.02 // volts, ohms, and k_e = k_t, in V s/rad or N m/A
	i0 := 0.3                  // the no-load current, 5% of stall: friction inside the motor
	w0, tStall, iStall := v/k, k*v/r, v/r
	fmt.Printf("no-load speed V/k_e = %.0f rad/s, %.0f rpm\n", w0, w0*60/(2*pi))
	fmt.Printf("stall: current V/R = %.1f A, torque k_t V/R = %.3f N m\n", iStall, tStall)
	fmt.Printf("most power, at half the stall torque: tau_stall omega_0 / 4 = %.2f W\n", tStall*w0/4)
	fmt.Println("with friction, 0.3 A of the current turns nothing:")
	fmt.Println("  torque (N m)  speed (rpm)  current (A)  power (W)  efficiency")
	for _, fraction := range []float64{0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9} {
		tau := fraction * (tStall - k*i0) // output torque, as a fraction of what is left at stall
		i := tau/k + i0
		w := (v - i*r) / k
		fmt.Printf("  %12.4f  %11.0f  %11.3f  %9.3f  %9.1f%%\n", tau, w*60/(2*pi), i, tau*w, tau*w/(v*i)*100)
	}
	best, bestI := 0.0, 0.0
	for n := 0; n <= 5700; n++ { // every milliamp from I_0 to stall
		i := i0 + float64(n)*0.001
		efficiency := (k*i - k*i0) * ((v - i*r) / k) / (v * i)
		if efficiency > best {
			best, bestI = efficiency, i
		}
	}
	fmt.Printf("peak efficiency %.1f%% at %.3f A; sqrt(I_0 I_stall) = %.3f A\n", best*100, bestI, math.Sqrt(i0*iStall))
	n, eta := 30, 0.8 // gear ratio and gearbox efficiency
	fmt.Printf("through %d:1 gears at %.0f%%, half stall torque becomes %.3f N m at %.1f rpm\n", n, eta*100,
		eta*float64(n)*tStall/2, w0/2/float64(n)*60/(2*pi))
}
