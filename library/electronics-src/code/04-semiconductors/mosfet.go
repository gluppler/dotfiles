// A MOSFET's drain current in its regions, its loss as a switch, and CMOS switching power.
package main

import "fmt"

var regions = []string{"off", "triode", "saturation"}

// drainCurrent is the square-law model. It returns the current and a region: 0 off, 1 triode, 2 saturation.
func drainCurrent(k, vth, vgs, vds float64) (float64, int) {
	vov := vgs - vth // the overdrive above threshold
	if vov <= 0 {
		return 0, 0
	}
	if vds < vov {
		return k * (vov*vds - 0.5*vds*vds), 1
	}
	return 0.5 * k * vov * vov, 2
}

func main() {
	k, vth := 2.0, 1.5 // A/V^2 and V
	for _, vgs := range []float64{1.0, 2.5, 3.3} {
		for _, vds := range []float64{0.2, 1.0, 3.0} {
			i, region := drainCurrent(k, vth, vgs, vds)
			fmt.Printf("v_GS %.1f V, v_DS %.1f V: %.3f A, %s\n", vgs, vds, i, regions[region])
		}
		if vgs > vth {
			fmt.Printf("  near v_DS = 0 it is a resistor of 1 / (k (v_GS - V_th)) = %.3f ohm\n", 1/(k*(vgs-vth)))
		}
	}
	for _, s := range [][2]float64{{2.0, 0.030}, {5.0, 0.030}, {10.0, 0.025}} {
		fmt.Printf("%.0f A through %.0f mohm: %.3f W\n", s[0], s[1]*1e3, s[0]*s[0]*s[1])
	}
	alpha, c := 0.1, 1e-9
	for _, s := range [][2]float64{{3.3, 100e6}, {1.8, 100e6}, {1.8, 50e6}, {1.0, 1e9}} {
		fmt.Printf("CMOS, alpha %.1f, 1 nF switched, %.1f V at %.0f MHz: %.1f mW\n", alpha, s[0], s[1]/1e6,
			alpha*c*s[0]*s[0]*s[1]*1e3)
	}
}
