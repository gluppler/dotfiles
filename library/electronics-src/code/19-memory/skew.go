// Inside a DDR byte lane each data bit is captured by the lane's strobe, so the bits must arrive together. A bit
// lasts one unit interval, UI = 1 / transfer rate; suppose the board may spend a tenth of it on differences
// between the lengths of a lane's traces. Signals travel at c / sqrt(er_eff): about 6.7 ps per mm buried in FR-4
// stripline (er 4.0) and 5.8 ps per mm on outer-layer microstrip (er_eff 3.0). The allowed difference in length is
// the budget divided by the delay per mm; one whole bit is UI / delay long on the board.
package main

import (
	"fmt"
	"math"
)

func main() {
	c := 0.299792458
	strip, micro := math.Sqrt(4.0)/c, math.Sqrt(3.0)/c
	fmt.Printf("delay: stripline %.3f ps/mm, microstrip %.3f ps/mm; budget 10 %% of a UI\n", strip, micro)
	fmt.Println("part        UI ps  budget ps  stripline mm  microstrip mm  mils  one bit, mm")
	names := []string{"DDR3-1600", "DDR4-2400", "DDR4-3200", "DDR5-4800", "DDR5-6400", "LPDDR5-8533"}
	rates := []float64{1600, 2400, 3200, 4800, 6400, 8533}
	for i, name := range names {
		ui := 1e6 / rates[i]
		budget := ui / 10
		fmt.Printf("%-11s%7.2f%11.3f%14.2f%15.2f%6.0f%13.1f\n", name, ui, budget, budget/strip, budget/micro,
			budget/strip/0.0254, ui/strip)
	}
}
