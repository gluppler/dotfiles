// Current through cables and connectors. Copper's resistance is rho L / A, with rho = 1.72e-8 ohm m at 20 C,
// and a wire of gauge n AWG has diameter 0.127 mm x 92^((36 - n) / 39). Each contact adds tens of milliohms. A
// supply loses voltage on the way out and back, so a USB cable at 3 A drops a large part of 5 V; USB Power
// Delivery raises the voltage, not the current, for more power, and the same loss becomes a small fraction.
// Contacts in parallel share a current, but neighbours warm each other, so a connector's rating per contact
// falls when many of them carry current.
package main

import (
	"fmt"
	"math"
)

func main() {
	rho := 1.72e-8
	gauges := []int{20, 24, 28, 32}
	loops := make([]float64, 4)
	fmt.Println("  AWG   diameter mm   area mm2   mohm per m")
	for k, n := range gauges {
		d := 0.127 * math.Pow(92, float64(36-n)/39)
		a := math.Pi * d * d / 4
		fmt.Printf("%5d%14.3f%11.4f%13.1f\n", n, d, a, rho/(a*1e-6)*1000)
		loops[k] = 2*rho/(a*1e-6) + 4*0.030
	}
	fmt.Println("a 1 m USB cable: power and ground wires, and four contacts of 30 mohm")
	fmt.Println("  AWG   loop ohm   drop in V at 0.5 A   1.5 A     3 A     5 A")
	for k := 0; k < 3; k++ {
		l := loops[k]
		fmt.Printf("%5d%11.3f%21.2f%8.2f%8.2f%8.2f\n", gauges[k], l, l*0.5, l*1.5, l*3.0, l*5.0)
	}
	loop := loops[1]
	fmt.Println("USB Power Delivery through the AWG 24 cable")
	fmt.Println("  contract      W   lost W   lost %")
	for _, x := range [][2]float64{{5.0, 3.0}, {9.0, 3.0}, {15.0, 3.0}, {20.0, 3.0}, {20.0, 5.0}, {48.0, 5.0}} {
		v, i := x[0], x[1]
		lost := i * i * loop
		fmt.Printf("  %3.0f V %.0f A%6.0f%9.2f%9.1f\n", v, i, v*i, lost, lost/(v*i)*100)
	}
	pins := math.Ceil(10 / (3 * 0.7))
	fmt.Printf("10 A on a 2.54 mm header rated 3 A a pin, 70 %% when every pin carries current: %.0f pins each way\n", pins)
}
