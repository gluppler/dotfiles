// Antennas and range. A wave's length is c / f. A quarter-wave monopole over a ground plane is about lambda / 4,
// and a printed one on FR-4 is shorter, because part of its field is in the board: here by the square root of
// (1 + 4.4) / 2. Between two antennas in free space the received power follows the Friis formula, in decibels
// Pr = Pt + Gt + Gr - 20 log10(4 pi d / lambda), and the range is where that falls to the receiver's sensitivity
// less a fade margin. Obstacles near the straight line between them matter as well: the first Fresnel zone, of
// radius sqrt(lambda d1 d2 / d), should be mostly clear, which is why long links need tall masts.
package main

import (
	"fmt"
	"math"
)

func main() {
	c := 299792458.0
	fmt.Println("  band        lambda mm   quarter wave mm   printed on FR-4 mm")
	bands := []string{"433 MHz", "868 MHz", "915 MHz", "2.4 GHz", "5.8 GHz"}
	for k, f := range []float64{433.92e6, 868e6, 915e6, 2.44e9, 5.8e9} {
		lam := c / f * 1000
		fmt.Printf("  %-10s%11.1f%18.1f%21.1f\n", bands[k], lam, lam/4, lam/4/math.Sqrt(2.7))
	}
	fmt.Println("  distance m   free-space loss dB at 433.92 MHz   at 2.44 GHz")
	for _, d := range []int{1, 10, 100, 1000} {
		low := 20 * math.Log10(4*math.Pi*float64(d)/(c/433.92e6))
		high := 20 * math.Log10(4*math.Pi*float64(d)/(c/2.44e9))
		fmt.Printf("%12d%35.2f%14.2f\n", d, low, high)
	}
	fmt.Println("range in free space, 2 dBi antennas at both ends, 10 dB fade margin")
	fmt.Println("  radio               Pt dBm   sensitivity dBm   allowed dB   range m")
	radios := []struct {
		name        string
		f, pt, sens float64
	}{{"BLE 1 Mb/s", 2.44e9, 0.0, -95.0}, {"Wi-Fi 54 Mb/s", 2.44e9, 17.0, -74.0},
		{"LoRa SF7 868 MHz", 868e6, 14.0, -123.0}, {"LoRa SF12 868 MHz", 868e6, 14.0, -137.0}}
	for _, x := range radios {
		allowed := x.pt + 2.0 + 2.0 - (x.sens + 10.0)
		d := c / x.f / (4 * math.Pi) * math.Pow(10, allowed/20)
		fmt.Printf("  %-20s%6.0f%18.0f%13.0f%10.0f\n", x.name, x.pt, x.sens, allowed, d)
	}
	fmt.Println("  link                 distance m   Fresnel radius at midpoint m")
	links := []struct {
		name string
		f, d float64
	}{{"2.44 GHz", 2.44e9, 100.0}, {"2.44 GHz", 2.44e9, 1000.0}, {"868 MHz", 868e6, 1000.0}, {"868 MHz", 868e6, 10000.0}}
	for _, x := range links {
		fmt.Printf("  %-20s%11.0f%30.2f\n", x.name, x.d, math.Sqrt(c/x.f*(x.d/2)*(x.d/2)/x.d))
	}
}
