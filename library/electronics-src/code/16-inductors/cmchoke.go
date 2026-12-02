// A common-mode choke: two windings on one core, wound so that the outgoing and returning currents of
// a signal or supply drive opposite fluxes, which cancel, while noise flowing out on both wires
// together drives the same flux in both. With inductance L per winding and mutual inductance M = k L,
// common-mode current, shared by the two windings in parallel, meets j w (L + M) / 2, while the wanted
// current, passing through both in series, meets only j w 2 (L - M), the leakage inductance. The
// capacitance across each winding limits it at high frequency. The 25 ohm load is the pair of 50 ohm
// line networks of a conducted-emission test, in parallel.
package main

import (
	"fmt"
	"math"
)

func main() {
	pi := math.Pi
	ell, k, cw := 2e-3, 0.998, 4e-12 // H per winding, coupling, F across each winding
	m := k * ell
	cm, dm := (ell+m)/2, 2*(ell-m)
	f0 := 1 / (2 * pi * math.Sqrt(cm*2*cw))
	fmt.Printf("2 mH a winding, coupling %.3f: common mode (L + M) / 2 = %.3f mH, differential 2 (L - M) = %.1f uH, "+
		"resonance with 4 pF a winding at %.2f MHz\n", k, cm*1e3, dm*1e6, f0/1e6)
	fmt.Println("     MHz   common mode |Z|   attenuation into 25 ohm   differential |Z|")
	for _, fq := range []float64{0.15, 0.5, 1.0, 3.0, 10.0, 30.0} {
		w := 2 * pi * fq * 1e6
		zc := w * cm / math.Abs(1-w*w*cm*2*cw) // both windings in parallel, with both capacitances
		zd := w * dm
		loss := 20 * math.Log10(math.Hypot(25, zc)/25)
		fmt.Printf("%8.2f %15.0f ohm %18.1f dB %17.2f ohm\n", fq, zc, loss, zd)
	}
	amps, turns := 3.0, 20
	fmt.Printf("%.0f A out on one wire and back on the other: the core sees %d x (%.0f - %.0f) = 0 ampere-turns, so "+
		"the load current cannot saturate it\n", amps, turns, amps, amps)
	fmt.Printf("a 10 mA common-mode current sees all %.1f ampere-turns\n", float64(turns)*0.010)
}
