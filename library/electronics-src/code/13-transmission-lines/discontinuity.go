// Small capacitors and inductors on a line: how big a dip, how much delay, and loaded impedance.
package main

import (
	"fmt"
	"math"
)

// shuntC gives the dip time constant of a capacitor partway along a line (also the delay it adds) and the limit.
func shuntC(z0, c, rise float64) (tau, limit float64) {
	return z0 * c / 2, 4e-12 * rise / 1e-9 // limit: C in pF below 4 x rise time in ns
}

func seriesL(z0, l, rise float64) (tau, limit float64) {
	return l / (2 * z0), 10e-9 * rise / 1e-9 // limit: L in nH below 10 x rise time in ns
}

// loaded: equal loads every spacing metres lower the impedance and slow the line.
func loaded(z0, delay, cLine, cLoad, spacing float64) (z, slower float64) {
	ratio := math.Sqrt(1 + cLoad/(cLine*spacing))
	return z0 / ratio, delay * ratio
}

func main() {
	z0, rise := 50.0, 0.5e-9
	tau, limit := shuntC(z0, 2e-12, rise)
	fmt.Printf("2 pF partway along a %.0f ohm line, %.0f ps edge: tau %.0f ps, delay added %.0f ps, limit %.1f pF\n",
		z0, rise*1e12, tau*1e12, tau*1e12, limit*1e12)
	tau, limit = seriesL(z0, 3e-9, rise)
	fmt.Printf("3 nH in series: tau %.0f ps, limit %.1f nH\n", tau*1e12, limit*1e9)
	z, d := loaded(z0, 6.03e-9, 120e-12, 3e-12, 0.025)
	fmt.Printf("3 pF every 25 mm on a line with 120 pF/m: Z0 falls to %.1f ohm, delay rises to %.2f ns/m\n", z, d*1e9)
}
