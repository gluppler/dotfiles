// Where a chip's power goes. Charging and discharging the capacitance it switches costs P = a C V^2 f, where
// a C is the capacitance switched each clock; leakage costs V I_leak, and the leakage current climbs steeply with
// the supply. The fastest clock a supply allows follows the alpha-power law, f_max proportional to
// (V - VT)^k / V, so lowering the voltage slows the chip. Energy per clock cycle, P / f, falls with the voltage
// until leakage, spread over ever slower cycles, takes over: there is a voltage of least energy per operation.
package main

import (
	"fmt"
	"math"
)

const ceff, vt, k, f1 = 0.5e-9, 0.35, 1.3, 2.8e9

func fmax(v float64) float64 { return f1 * (math.Pow(v-vt, k) / v) / math.Pow(1-vt, k) }

func leak(v float64) float64 { return 0.08 * math.Exp((v-1.0)/0.3) }

func main() {
	fmt.Println("one core: switched capacitance 0.5 nF, VT 0.35 V, 2.8 GHz at 1.0 V")
	fmt.Println("  supply    clock    dynamic   leakage    total   per cycle")
	for _, v := range []float64{0.37, 0.40, 0.45, 0.60, 0.80, 1.00, 1.10} {
		f := fmax(v)
		dyn, lk := ceff*v*v*f, v*leak(v)
		fmt.Printf("  %.2f V %6.3f GHz %7.3f W %7.4f W %7.3f W %7.1f pJ\n", v, f/1e9, dyn, lk, dyn+lk, (dyn+lk)/f*1e12)
	}
	best, vbest := 1.0, 0.0
	for i := 36; i < 111; i++ {
		v := float64(i) / 100
		e := (ceff*v*v*fmax(v) + v*leak(v)) / fmax(v)
		if e < best {
			best, vbest = e, v
		}
	}
	fmt.Printf("least energy per cycle: %.1f pJ at %.2f V, %.3f GHz\n", best*1e12, vbest, fmax(vbest)/1e9)
	cycles, deadline, lo, hi := 1.2e9, 1.0, 0.36, 1.10
	for i := 0; i < 50; i++ {
		mid := (lo + hi) / 2
		if fmax(mid) < cycles/deadline {
			lo = mid
		} else {
			hi = mid
		}
	}
	v := hi
	slow := cycles * (ceff*v*v + v*leak(v)/fmax(v))
	busy := cycles / fmax(1.0)
	fast := cycles * (ceff + leak(1.0)/fmax(1.0))
	fmt.Println("1.2 billion cycles due in 1 s:")
	fmt.Printf("  slowed to %.3f V and 1.2 GHz: %.3f J\n", v, slow)
	fmt.Printf("  at 1.0 V, done in %.3f s, then power-gated at 2 mW: %.3f J\n", busy, fast+0.002*(deadline-busy))
	fmt.Printf("  at 1.0 V, then idling with the clock stopped but leaking: %.3f J\n", fast+leak(1.0)*(deadline-busy))
}
