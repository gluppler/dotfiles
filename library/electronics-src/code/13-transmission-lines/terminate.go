// Choosing termination resistors, and what each one costs in current and power.
package main

import "fmt"

// thevenin gives the pull-up and pull-down whose parallel value is z0 and whose open voltage is vtt.
func thevenin(vcc, vtt, z0 float64) (up, down float64) {
	return z0 * vcc / vtt, z0 * vcc / (vcc - vtt)
}

func main() {
	// Variables, not constants: Go would otherwise work these out exactly at compile time.
	vcc, z0, rOut, delay, clock := 3.3, 50.0, 15.0, 2e-9, 10e-9
	fmt.Printf("%.1f V driver with %.0f ohm output resistance, %.0f ohm line, %.0f ns long:\n", vcc, rOut, z0, delay*1e9)
	fmt.Printf("  series: %.0f ohm at the driver; no current once the line settles\n", z0-rOut)
	fmt.Printf("  end, to ground: %.1f mA and %.1f mW while high\n", vcc/z0*1e3, vcc*vcc/z0*1e3)
	up, down := thevenin(vcc, vcc/2, z0)
	fmt.Printf("  Thevenin to %.2f V: %.0f ohm up, %.0f ohm down; %.1f mW while driven, %.1f mA either way\n",
		vcc/2, up, down, vcc*vcc/down*1e3, vcc/2/z0*1e3)
	fmt.Printf("  RC, DC-balanced data: %.0f ohm, %.1f mW; C at least %.1f nF (RC ten clock periods of %.0f ns)\n",
		z0, vcc*vcc/(4*z0)*1e3, 10*clock/z0*1e9, clock*1e9)
	fmt.Printf("  round trip %.0f ns: ringing is likely without termination once that exceeds the rise time\n", 2*delay*1e9)
}
