// Heat in power semiconductors. Heat flows from the junction through the case and a heatsink to the
// air, and each step has a thermal resistance in degrees per watt; in series they add, as resistors do:
// TJ = TA + P (thJC + thCS + thSA). A datasheet's maximum power assumes the case held at 25 C; at a case
// temperature TC the part may dissipate only (TJmax - TC) / thJC. Small packages shed their heat through
// the board's copper and are rated junction to ambient, for a stated area of copper.
package main

import "fmt"

func main() {
	vin, vout, amps := 12.0, 5.0, 1.5 // a linear regulator
	ta, tj := 40.0, 110.0             // the hottest air, and the junction temperature aimed for
	p := (vin - vout) * amps
	total := (tj - ta) / p
	fmt.Printf("linear regulator, 12 V to 5 V at 1.5 A: %.1f W to get rid of\n", p)
	fmt.Printf("for the junction to stay at %.0f C in %.0f C air: %.2f C/W in all\n", tj, ta, total)
	jc := 1.5 // junction to case, C/W
	names := []string{"bare tab, thin grease  ", "mica washer and grease ", "insulating silicone pad"}
	css := []float64{0.2, 0.5, 1.5}
	for i := range names {
		fmt.Printf("  %s: heatsink at most %.2f C/W\n", names[i], total-jc-css[i])
	}
	tjmax := 175.0
	jc = 1.0
	fmt.Println("a part rated 150 W with its case at 25 C, junction limit 175 C:")
	for _, tc := range []float64{25.0, 75.0, 100.0, 125.0, 150.0} {
		fmt.Printf("  case at %3.0f C: %5.1f W\n", tc, (tjmax-tc)/jc)
	}
	power, air, limit := 0.8, 50.0, 150.0
	fmt.Println("0.8 W in 50 C air, typical junction-to-ambient figures on a small board:")
	packs := []string{"SOT-23            ", "SOT-223           ", "DPAK              ", "D2PAK             ",
		"TO-220 in free air"}
	jas := []float64{300.0, 70.0, 55.0, 40.0, 62.0}
	for i := range packs {
		t := air + power*jas[i]
		verdict := "too hot"
		if t <= limit {
			verdict = "fine"
		}
		fmt.Printf("  %s %4.0f C/W: junction %4.0f C, %s\n", packs[i], jas[i], t, verdict)
	}
}
