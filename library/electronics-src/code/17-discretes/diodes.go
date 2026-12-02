// Losses in diodes. Conducting, a diode behaves like a fixed drop V0 plus a small resistance r, so it
// loses V0 Iavg + r Irms^2. A PN diode switched off while carrying current first conducts backwards
// until its stored charge Qrr is swept out, roughly trr Irrm / 2, and in a converter that costs about
// Qrr V f. A Schottky diode stores no charge but leaks far more, and its leakage roughly doubles for
// every 10 C, which can run away when the diode is hot and the reverse voltage high.
package main

import (
	"fmt"
	"math"
)

func main() {
	iavg, duty := 2.0, 0.5
	irms := iavg / math.Sqrt(duty) // 4 A pulses for half of each cycle
	fmt.Printf("2 A average as 4 A pulses at half duty: rms %.3f A\n", irms)
	names := []string{"silicon rectifier  ", "ultrafast silicon  ", "Schottky, 45 V     ", "SiC Schottky, 650 V"}
	v0s := []float64{0.75, 0.85, 0.35, 0.90}
	rs := []float64{0.050, 0.060, 0.040, 0.150}
	for i := range names {
		fmt.Printf("  %s V0 %.2f V, r %3.0f mOhm: %.2f W\n", names[i], v0s[i], rs[i]*1000, v0s[i]*iavg+rs[i]*irms*irms)
	}
	v, f := 48.0, 100e3
	fmt.Println("recovery in a 48 V, 100 kHz converter:")
	kinds := []string{"ultrafast, 35 ns", "fast, 200 ns    ", "standard, 2 us  "}
	trrs := []float64{35e-9, 200e-9, 2e-6}
	irrms := []float64{1.6, 3.0, 4.0}
	for i := range kinds {
		qrr := trrs[i] * irrms[i] / 2
		fmt.Printf("  %s Qrr %6.1f nC: %6.3f W\n", kinds[i], qrr*1e9, qrr*v*f)
	}
	ir25, vr := 50e-6, 40.0
	fmt.Println("a 45 V Schottky at 40 V reverse, leaking 50 uA at 25 C:")
	for t := 25; t <= 125; t += 25 {
		ir := ir25 * math.Pow(2, float64(t-25)/10)
		fmt.Printf("  %3d C: %7.3f mA, %6.3f W\n", t, ir*1e3, ir*vr)
	}
}
