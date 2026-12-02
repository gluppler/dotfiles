// Batteries. A cell's capacity in ampere-hours times its average voltage is its energy. At high current a cell
// delivers less: Peukert's law models this as t = H (C / (I H))^k, where the capacity C is rated over H hours and
// k is a little above 1 for lithium cells and well above 1 for lead-acid. Every cell has an internal resistance,
// so a load pulse drops its terminal voltage by I R; a coin cell of 10 to 30 ohm sags under a radio's 15 mA burst,
// and a capacitor beside it, C = I t / dV, supplies the burst instead.
package main

import (
	"fmt"
	"math"
)

func main() {
	fmt.Println("  cell                   V   cutoff V    mAh       Wh   mass g   Wh/kg")
	cells := []struct {
		name   string
		v, cut float64
		mah    int
		g      float64
	}{{"CR2032 lithium coin", 3.0, 2.0, 225, 3.0}, {"AA alkaline", 1.5, 0.9, 2500, 23.0}, {"AA NiMH", 1.2, 1.0, 2000, 26.0},
		{"18650 Li-ion", 3.6, 2.5, 3000, 47.0}, {"18650 LiFePO4", 3.2, 2.5, 1500, 41.0},
		{"12 V lead-acid", 12.0, 10.5, 7000, 2100.0}}
	for _, x := range cells {
		wh := x.v * float64(x.mah) / 1000
		fmt.Printf("  %-20s%5.1f%11.1f%7d%9.3f%9.0f%8.1f\n", x.name, x.v, x.cut, x.mah, wh, x.g, wh/(x.g/1000))
	}
	fmt.Println("Peukert: running time and capacity actually delivered")
	packs := []struct {
		name               string
		capacity, hours, k float64
		loads              []float64
	}{{"12 V 7 Ah lead-acid, rated over 20 h, k 1.25", 7.0, 20.0, 1.25, []float64{0.35, 1.0, 3.5, 7.0}},
		{"3 Ah Li-ion, rated over 5 h, k 1.05", 3.0, 5.0, 1.05, []float64{0.6, 1.5, 3.0, 6.0}}}
	for _, x := range packs {
		fmt.Println("  " + x.name)
		fmt.Println("    load A   hours   naive hours   Ah delivered")
		for _, amps := range x.loads {
			t := x.hours * math.Pow(x.capacity/(amps*x.hours), x.k)
			fmt.Printf("%10.2f%8.2f%14.2f%15.2f\n", amps, t, x.capacity/amps, amps*t)
		}
	}
	fmt.Println("a CR2032 under a 15 mA radio burst")
	fmt.Println("  internal ohm   sag V   fresh, at 3.0 V   half used, at 2.8 V")
	for _, r := range []int{10, 20, 30} {
		sag := 0.015 * float64(r)
		fmt.Printf("%14d%8.2f%18.2f%22.2f\n", r, sag, 3.0-sag, 2.8-sag)
	}
	fmt.Printf("a capacitor carrying the 15 mA burst for 2 ms with 0.3 V sag: %.0f uF\n", 0.015*0.002/0.3*1e6)
}
