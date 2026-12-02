// An optocoupler: an LED shining on a phototransistor across an insulating gap. The output current is
// the LED current times the current transfer ratio, IC = CTR IF, and CTR varies widely from part to part,
// falls as the LED ages and changes with temperature, so a design must work at the lowest. The pull-up
// must be large enough that this lowest current still pulls the output low: RL >= (VCC - VOL) / (CTR IF).
// A larger pull-up makes the phototransistor slower, so the speed is set by the datasheet's times at it.
package main

import "fmt"

var e24 = []float64{1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0, 3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2,
	6.8, 7.5, 8.2, 9.1}

// above gives the smallest E24 value not below x.
func above(x float64) float64 {
	d := 1.0
	for d*10 <= x {
		d *= 10
	}
	for _, v := range e24 {
		if v*d >= x {
			return v * d
		}
	}
	return 10 * d
}

func main() {
	vgpio, vf, want := 3.3, 1.2, 0.005
	rled := above((vgpio - vf) / want)
	iled := (vgpio - vf) / rled
	fmt.Printf("LED from a 3.3 V pin at 5 mA: %.0f ohm, giving %.2f mA\n", rled, iled*1000)
	ctr, ageing, hot := 0.5, 0.7, 0.8
	worst := ctr * ageing * hot
	ic := worst * iled
	fmt.Printf("CTR at least %.0f %%, kept to %.0f %% by an aged LED and %.0f %% when hot: %.0f %%, %.2f mA\n", ctr*100,
		ageing*100, hot*100, worst*100, ic*1000)
	vcc, vol := 5.0, 0.4
	rl := above((vcc - vol) / ic)
	fmt.Printf("pull-up to 5 V for 0.4 V low: at least %.0f ohm, use %.0f\n", (vcc-vol)/ic, rl)
	ton, toff := 10e-6, 25e-6
	fmt.Printf("turning on in %.0f us and off in %.0f us at that load: about %.1f kbit/s at most\n", ton*1e6, toff*1e6,
		1/(ton+toff)/1000)
}
