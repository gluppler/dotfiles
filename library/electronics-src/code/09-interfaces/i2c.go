// I2C pull-ups: the smallest resistor a driver can pull low and the largest that still rises in
// time, for each mode and bus capacitance; pull-ups in parallel; and the wired AND of
// open-drain outputs.
package main

import (
	"fmt"
	"math"
)

func main() {
	high, low := 0.7, 0.3
	fmt.Printf("0.8473 is ln(0.7 / 0.3) = %.4f: rising from 30%% to 70%% takes R C ln(0.7 / 0.3)\n", math.Log(high/low))
	vdd, vol := 3.3, 0.4
	type mode struct {
		name    string
		tr, iol float64
	}
	for _, m := range []mode{{"standard", 1000e-9, 0.003}, {"fast", 300e-9, 0.003}, {"fast-mode plus", 120e-9, 0.020}} {
		rMin := (vdd - vol) / m.iol
		for _, cb := range []float64{50e-12, 100e-12, 200e-12, 400e-12} {
			rMax := m.tr / (0.8473 * cb)
			verdict := "too much capacitance"
			if rMax >= rMin {
				verdict = "works"
			}
			fmt.Printf("%-14s %3.0f pF: R from %4.0f to %5.0f ohms, %s\n", m.name, cb*1e12, rMin, rMax, verdict)
		}
	}
	rMin := (vdd - vol) / 0.003
	three, one := 3.0, 1.0
	words := []string{"three boards with 4.7k each", "and a 2.2k on the main board"}
	conductance := []float64{three / 4700, three/4700 + one/2200}
	for k := range words {
		r := 1 / conductance[k]
		verdict := "too strong"
		if r >= rMin {
			verdict = "fine"
		}
		fmt.Printf("%s: %4.0f ohms in parallel, %s for fast mode\n", words[k], r, verdict)
	}
	fmt.Println("open drain: each output pulls low or lets go, and the pull-up raises the line")
	name := []string{"pulls low", "lets go  "} // 1: lets go
	for a := 0; a <= 1; a++ {
		for b := 0; b <= 1; b++ {
			fmt.Printf("  A %s, B %s: line %d\n", name[a], name[b], a&b)
		}
	}
}
