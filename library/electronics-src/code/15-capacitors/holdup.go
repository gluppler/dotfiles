// Capacitors that store energy. A reservoir after a full-wave rectifier sags between peaks by about
// dV = I / (2 f C). Falling from V1 to V2 a capacitor gives up C (V1^2 - V2^2) / 2, which carries a
// constant power P for t = C (V1^2 - V2^2) / (2 P), or a constant current I for t = C (V1 - V2) / I.
// A supercapacitor cell stands only about 2.7 V, so cells are stacked, and its ESR drops I ESR at once.
package main

import (
	"fmt"
	"math"
)

func main() {
	f, load := 50.0, 1.0 // mains frequency, Hz; load current, A
	fmt.Println("reservoir after a full-wave rectifier, 1 A at 50 Hz:")
	for _, c := range []float64{2200e-6, 4700e-6, 10000e-6} {
		fmt.Printf("  %6.0f uF: ripple %.3f V peak to peak\n", c*1e6, load/(2*f*c))
	}
	power, v1, v2, gap := 100.0, 400.0, 300.0, 0.02 // W, V, V, s
	need := 2 * power * gap / (v1*v1 - v2*v2)
	fmt.Printf("to carry %.0f W through a %.0f ms gap, falling from %.0f to %.0f V: C >= %.1f uF\n", power, gap*1000, v1, v2,
		need*1e6)
	for _, frac := range []float64{0.5, 0.7} {
		fmt.Printf("discharged to %.0f%% of its voltage, a capacitor has given up %.0f%% of its energy\n", frac*100,
			(1-frac*frac)*100)
	}
	c, amps := 0.47, 1e-6 // F, A: a clock chip kept running
	v1, v2 = 3.3, 1.8
	t := c * (v1 - v2) / amps
	fmt.Printf("0.47 F from 3.3 to 1.8 V at 1 uA keeps a clock running %.1f hours (%.2f days)\n", t/3600, t/86400)
	cell, each, esr, rail := 2.7, 10.0, 0.02, 5.0 // V, F, Ohm, V
	cells := int(math.Ceil(rail / cell))
	fmt.Printf("a %.1f V stack needs %d cells of %.1f V: %.1f F with %.0f mOhm\n", rail, cells, cell, each/float64(cells),
		esr*float64(cells)*1000)
	for _, amps := range []float64{1.0, 10.0} {
		drop := amps * esr * float64(cells)
		t := each / float64(cells) * (rail - drop - 3.0) / amps
		fmt.Printf("  %4.1f A: %.2f V lost at once, then %.2f s before the rail reaches 3.0 V\n", amps, drop, t)
	}
}
