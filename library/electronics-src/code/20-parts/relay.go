// A relay coil is an inductance L in series with a resistance R. At its rated voltage it draws V / R; once the
// armature has pulled in it holds at well under that, and since a coil's power goes as the square of its voltage,
// driving it with PWM after pull-in saves most of the power. When the driver turns off, the coil's current must
// keep flowing somewhere. Through a plain diode it decays slowly, with time constant L / R, so the contacts open
// late and slowly; a Zener in series with the diode lets the switch's voltage rise to V + Vz + Vd and stops the
// current in t = (L / R) ln(1 + I R / (Vz + Vd)). The Verilog module is the driver: full on for the pull-in time,
// then PWM; its testbench counts in clocks rather than milliseconds.
package main

import (
	"fmt"
	"math"
)

func main() {
	fmt.Println("  coil      ohm     mA    mW   held by PWM at 40 %, mW")
	for _, x := range [][2]float64{{5.0, 70.0}, {12.0, 400.0}, {24.0, 1600.0}} {
		v, r := x[0], x[1]
		fmt.Printf("  %4.0f V%8.0f%7.1f%6.0f%12.1f\n", v, r, v/r*1000, v*v/r*1000, 0.16*v*v/r*1000)
	}
	inductance, r, v := 0.5, 400.0, 12.0
	i := v / r
	tau := inductance / r
	fmt.Printf("the 12 V coil, %.1f H: %.0f mA, L / R = %.3f ms\n", inductance, i*1000, tau*1000)
	fmt.Println("  clamp                 switch sees V   current gone after ms")
	names := []string{"diode", "diode and 12 V Zener", "diode and 24 V Zener", "diode and 33 V Zener"}
	for k, clamp := range []float64{0.7, 12.7, 24.7, 33.7} {
		fmt.Printf("  %-22s%13.1f%24.3f\n", names[k], v+clamp, tau*math.Log(1+i*r/clamp)*1000)
	}
	fmt.Printf("with no clamp, stopping %.0f mA in 100 ns would take L dI/dt = %.0f V; something breaks down first\n",
		i*1000, inductance*i/100e-9)
	pull, period, high := 6, 5, 2
	t, phase := 0, 0
	ons, drives := "", ""
	for cycle := 0; cycle < 26; cycle++ {
		on := cycle >= 2 && cycle < 22
		drive := 0
		if !on {
			t, phase = 0, 0
		} else if t < pull {
			t++
			drive = 1
		} else {
			if phase < high {
				drive = 1
			}
			if phase == period-1 {
				phase = 0
			} else {
				phase++
			}
		}
		if on {
			ons += "1"
		} else {
			ons += "0"
		}
		drives += fmt.Sprint(drive)
	}
	fmt.Printf("driver: pull-in for %d clocks, then %d of every %d\n", pull, high, period)
	fmt.Println("  on     " + ons)
	fmt.Println("  drive  " + drives)
}
