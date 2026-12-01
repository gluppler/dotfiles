// Charging a small LiPo cell through an MCP73831, whose PROG resistor sets the current,
// I = 1000 V / R_PROG. Then a simple cell, a voltage rising in a straight line from 3.0 V empty
// to 4.2 V full behind 1 ohm of resistance, charged a second at a time: constant current until
// the charger's 4.2 V limit, then constant voltage until the current falls to a tenth.
package main

import "fmt"

func main() {
	thousand := 1000.0
	for _, rProg := range []int{2000, 4700, 6800, 10000, 20000} {
		fmt.Printf("R_PROG %4.1f k: %5.1f mA\n", float64(rProg)/thousand, thousand/float64(rProg)*1000)
	}
	capacity := 0.150        // Ah: a 150 mAh cell
	target := capacity * 1.0 // 1C
	fit := 6800.0
	fmt.Printf("for 1C on a %.0f mAh cell: R_PROG = %.0f ohms; fit 6.8k, %.1f mA\n", capacity*1000, thousand/target,
		thousand/fit*1000)
	setting, resistance, soc := thousand/fit, 1.0, 0.1
	full, empty, span := 4.2, 3.0, 1.2
	t, switched := 0, 0
	for {
		ocv := empty + span*soc // the cell's own voltage
		current := setting
		if ocv+current*resistance > full { // the charger holds 4.2 V at the cell
			current = (full - ocv) / resistance
			if switched == 0 {
				switched = t
			}
		}
		if current < setting/10 {
			break
		}
		if t%600 == 0 {
			phase := "constant voltage"
			if switched == 0 {
				phase = "constant current"
			}
			fmt.Printf("%3d min: cell %.3f V, %5.1f mA, %4.1f%% charged, %s\n", t/60, ocv+current*resistance,
				current*1000, soc*100, phase)
		}
		soc += current / (capacity * 3600) // one second's charge
		t++
	}
	fmt.Printf("constant voltage from %.1f min; the current fell to a tenth at %.1f min, %.1f%% charged\n",
		float64(switched)/60, float64(t)/60, soc*100)
}
