// A quartz crystal is a mechanical resonator. Electrically it is a series branch, motional inductance Lm,
// capacitance Cm and resistance ESR, beside the holder's capacitance C0. A Pierce oscillator loads it with two
// capacitors in series and the board's stray capacitance, CL = C1 C2 / (C1 + C2) + Cstray, and the crystal runs
// where it resonates with that load, a little above its series resonance: f = fs (1 + Cm / (2 (C0 + CL))). The
// maker calibrates the frequency at one load, and any other load pulls it. The amplifier must overcome the ESR:
// its transconductance must exceed gm_crit = 4 ESR (2 pi f)^2 (C0 + CL)^2, by five times as the usual rule. The
// power lost in the ESR, the drive level, must stay within the crystal's rating; here the crystal sees 1 V peak.
package main

import (
	"fmt"
	"math"
)

func main() {
	e12 := []float64{4.7, 5.6, 6.8, 8.2, 10.0, 12.0, 15.0, 18.0, 22.0, 27.0, 33.0, 39.0, 47.0}
	stray := 4.5
	fmt.Printf("Pierce oscillator, stray %.1f pF: C1 = C2 = 2 (CL - Cstray), then the nearest E12 value\n", stray)
	fmt.Println("  crystal            CL pF  C1=C2 pF  E12 pF  CL got  error ppm  gm_crit uA/V  drive uW")
	crystals := []struct {
		name               string
		f, cl, c0, cm, esr float64
	}{
		{"32.768 kHz fork", 32768.0, 12.5, 1.3, 0.0025, 70000.0},
		{"8 MHz HC-49/S", 8e6, 20.0, 5.0, 0.015, 80.0},
		{"16 MHz 3.2x2.5", 16e6, 18.0, 3.0, 0.005, 40.0},
		{"25 MHz 2.5x2.0", 25e6, 9.0, 2.0, 0.004, 50.0},
		{"40 MHz 2.0x1.6", 40e6, 8.0, 1.5, 0.004, 60.0},
	}
	for _, x := range crystals {
		exact := 2 * (x.cl - stray)
		best := e12[0]
		for _, c := range e12 {
			if math.Abs(c-exact) < math.Abs(best-exact) {
				best = c
			}
		}
		got := best/2 + stray
		errPPM := x.cm / 2 * (1/(x.c0+got) - 1/(x.c0+x.cl)) * 1e6
		w := 2 * math.Pi * x.f
		load := (x.c0 + x.cl) * 1e-12
		gm := 4 * x.esr * w * w * load * load * 1e6
		irms := w * load / math.Sqrt(2)
		fmt.Printf("  %-17s%6.1f%10.1f%8.1f%8.2f%11.2f%14.2f%10.2f\n", x.name, x.cl, exact, best, got, errPPM, gm,
			irms*irms*x.esr*1e6)
	}
	fmt.Println("the 16 MHz crystal, calibrated at 18 pF, under other loads")
	fmt.Println("  load pF   offset ppm   offset Hz")
	for _, load := range []float64{10.0, 14.0, 18.0, 22.0, 26.0} {
		ppm := 0.005 / 2 * (1/(3.0+load) - 1/(3.0+18.0)) * 1e6
		fmt.Printf("%9.1f%13.2f%12.1f\n", load, ppm, ppm*16)
	}
	fmt.Printf("pulling at 18 pF: %.2f ppm per pF\n", 0.005/(2*21.0*21.0)*1e6)
	w := 2 * math.Pi * 16e6
	gm := 4 * 40.0 * w * w * 21e-12 * 21e-12
	for _, amp := range []float64{1.5e-3, 5e-3, 12e-3} {
		margin := amp / gm
		verdict := "too little"
		if margin >= 5 {
			verdict = "enough"
		}
		fmt.Printf("an amplifier of %.1f mA/V gives the 16 MHz crystal a margin of %.2f: %s\n", amp*1000, margin, verdict)
	}
}
