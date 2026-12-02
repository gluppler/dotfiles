// Driving a MOSFET's gate. Switching means delivering the gate charge Qg; the drain voltage swings while
// the gate waits on its Miller plateau, for about Qgd / IG, and the driver spends Qg VDRV a cycle, so it
// draws Qg VDRV f. In a half bridge one switch must be fully off before the other turns on: the dead time
// must exceed the slowest turn-off, delay plus fall, less the quickest turn-on delay. The hardware makes
// two gate signals from one PWM signal, turning each on only once the PWM has held its new level for DEAD
// clocks, so the two are never on together.
package main

import (
	"fmt"
	"math"
)

func main() {
	qg, qgd, vdrv, vplat, rg, f := 40e-9, 12e-9, 10.0, 4.5, 5.0, 200e3
	ig := (vdrv - vplat) / rg
	t := qgd / ig
	fmt.Printf("Qg %.0f nC, Qgd %.0f nC, 10 V through 5 ohm: %.2f A on the plateau, the drain swings in about %.1f ns\n",
		qg*1e9, qgd*1e9, ig, t*1e9)
	fmt.Printf("the driver draws %.0f mW at 200 kHz\n", qg*vdrv*f*1000)
	for _, v := range []float64{24.0, 48.0} {
		fmt.Printf("  switching %.0f V at 10 A: about %.2f W in the transitions, on and off\n", v, v*10.0*t*f)
	}
	doff, tf, don := 40e-9, 20e-9, 10e-9
	need := (doff + tf - don) * 1.3
	fmt.Printf("turn-off delay 40 ns, fall 20 ns, turn-on delay 10 ns, 30 %% margin: dead time %.0f ns, %d clocks of "+
		"10 ns\n", need*1e9, int(math.Ceil(need/10e-9)))
	const period, duty, dead = 24, 10, 3
	history := make([]int, dead)
	count, both, gaps := 0, 0, 0
	hiLine, loLine := "", ""
	for step := 0; step < 48; step++ {
		pwm := 0
		if count < duty {
			pwm = 1
		}
		allHi, allLo := true, true
		for _, h := range history {
			allHi = allHi && h == 1
			allLo = allLo && h == 0
		}
		hi, lo := 0, 0
		if pwm == 1 && allHi {
			hi = 1
		}
		if pwm == 0 && allLo {
			lo = 1
		}
		history = append([]int{pwm}, history[:dead-1]...)
		if count == period-1 {
			count = 0
		} else {
			count++
		}
		if hi == 1 {
			hiLine += "#"
		} else {
			hiLine += "."
		}
		if lo == 1 {
			loLine += "#"
		} else {
			loLine += "."
		}
		both += hi * lo
		gaps += (1 - hi) * (1 - lo)
	}
	fmt.Printf("two periods of 24 clocks, PWM high for 10, dead time %d clocks:\n", dead)
	fmt.Println("  high side " + hiLine)
	fmt.Println("  low side  " + loLine)
	fmt.Printf("  clocks with both on: %d; with both off: %d\n", both, gaps)
}
