// Two hazards at a chip's pins. Static: the human body model discharges 100 pF through 1.5 kohm into a pin,
// a peak of V / (R + r) decaying with tau = (R + r) C; the on-chip clamp, of resistance r, carries it and
// absorbs about I^2 r tau / 2. Ground bounce: an output charging C through V in a rise time tr draws a current
// whose slope is at least 4 C V / tr^2, and N outputs switching together through a ground path of
// inductance L lift the chip's ground by L N di/dt.
package main

import "fmt"

func main() {
	c, r := 100e-12, 1500.0
	for _, clamp := range []float64{1.0, 4.0} {
		for _, volts := range []float64{2000.0, 4000.0, 8000.0} {
			ip := volts / (r + clamp)
			tau := (r + clamp) * c
			fmt.Printf("HBM %.0f kV, clamp %.0f ohm: peak %.2f A, tau %.0f ns, pin %.1f V past the rail, %.2f uJ in the clamp\n",
				volts/1000, clamp, ip, tau*1e9, ip*clamp, ip*ip*clamp*tau/2*1e6)
		}
	}
	cl, v := 15e-12, 3.3
	fmt.Println("ground bounce, outputs into 15 pF at 3.3 V; logic LOW is guaranteed only below 0.8 V")
	cases := []struct {
		name           string
		pins, lpin, tr float64
	}{
		{"QFP, 4 ground pins of 5 nH", 4, 5e-9, 2e-9},
		{"QFN, 6 ground pins of 1.5 nH", 6, 1.5e-9, 2e-9},
		{"BGA, 16 ground balls of 0.8 nH", 16, 0.8e-9, 2e-9},
		{"QFP with edges slowed to 4 ns", 4, 5e-9, 4e-9},
	}
	for _, k := range cases {
		didt := 4 * cl * v / (k.tr * k.tr)
		row := fmt.Sprintf("  %-31s", k.name)
		for _, n := range []int{8, 16, 32} {
			row += fmt.Sprintf("%4d out %5.2f V", n, k.lpin/k.pins*float64(n)*didt)
		}
		fmt.Println(row)
	}
}
