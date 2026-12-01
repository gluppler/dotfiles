// A ferrite bead: a lossy inductor. Below a few megahertz it is a small inductance; higher up the
// ferrite's losses make it a resistance, which turns noise into heat. A model: L, R and C in parallel,
// in series with the resistance of the conductor, gives |Z| = sqrt(R_s^2 + X^2) as datasheets plot it.
// Between a source Zs and a load Zl it attenuates by IL = 20 log10 |Zs + Zl + Zb| / |Zs + Zl|. Direct
// current saturates the ferrite and lowers its impedance. The model's numbers are illustrative.
package main

import (
	"fmt"
	"math"
)

var rdc, ell0, rp, cp = 0.15, 1.5e-6, 800.0, 0.25e-12 // ohm, H, ohm, F

// bead gives the series resistance and reactance of the bead at fq with a direct current through it.
func bead(fq, amps float64) (float64, float64) {
	pi := math.Pi
	w := 2 * pi * fq
	ell := ell0 / (1 + amps/0.3)
	g, b := 1/rp, w*cp-1/(w*ell) // admittance of the parallel L, R and C
	mag := g*g + b*b
	return rdc + g/mag, -b / mag
}

func main() {
	pi := math.Pi
	fmt.Println("    MHz        R        X      |Z|   |Z| at 0.5 A   loss in 50 ohm   on a 0.1 ohm supply")
	for _, fq := range []float64{1e6, 10e6, 30e6, 100e6, 300e6, 1e9} {
		r, x := bead(fq, 0.0)
		r5, x5 := bead(fq, 0.5)
		signal := 20 * math.Log10(math.Hypot(100+r, x)/100)
		supply := 20 * math.Log10(math.Hypot(0.1+r, x)/0.1)
		fmt.Printf("%7.0f %8.1f %8.1f %8.1f %11.1f %13.1f dB %15.1f dB\n", fq/1e6, r, x, math.Hypot(r, x),
			math.Hypot(r5, x5), signal, supply)
	}
	c, esr := 10e-6, 0.010 // the capacitor after the bead
	f0 := 1 / (2 * pi * math.Sqrt(ell0*c))
	gain := math.Sqrt(ell0/c) / (rdc + esr)
	fmt.Printf("bead with 10 uF after it: resonates at %.1f kHz and there gains x%.2f (%.1f dB) instead of filtering\n",
		f0/1e3, gain, 20*math.Log10(gain))
	extra := 2*math.Sqrt(ell0/c) - rdc - esr
	fmt.Printf("about %.2f ohm more in series, or a lossy capacitor, brings Q down to 0.5 and the peak goes\n", extra)
}
