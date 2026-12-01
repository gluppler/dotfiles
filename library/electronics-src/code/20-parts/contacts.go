// Switch and relay contacts. A contact's resistance, tens of milliohms, warms it as I^2 R, and grows as the
// contact wears. Opening a contact on an inductive load draws an arc, because the coil drives its current on
// across the gap. A capacitor across the contact takes the current instead; to hold the voltage below V it must
// store the coil's energy, C >= L I^2 / V^2. A resistor in series with it limits the current when the contact
// next closes on the charged capacitor, R >= Vsupply / Iclose, but makes a step of I R when the contact opens, so
// R <= V / I. Lamps and motors draw several times their running current when switched on, so a contact's rating
// must cover the surge.
package main

import "fmt"

func main() {
	fmt.Println("  current A   30 mohm, mW   100 mohm when worn, mW")
	for _, i := range []float64{0.1, 1.0, 5.0, 10.0} {
		fmt.Printf("%11.1f%14.1f%24.1f\n", i, i*i*0.03*1000, i*i*0.1*1000)
	}
	vmax := 300.0
	fmt.Printf("an RC across the contact, keeping it below %.0f V and the closing current below 1 A\n", vmax)
	fmt.Println("  load                  V     A   L mH   C at least uF   R from   R to, ohm")
	loads := []struct {
		name     string
		v, i, mh float64
	}{{"solenoid valve", 24.0, 0.5, 50.0}, {"contactor coil", 24.0, 0.2, 300.0}, {"motor brake", 48.0, 1.0, 100.0}}
	for _, x := range loads {
		c := x.mh / 1000 * x.i * x.i / (vmax * vmax)
		fmt.Printf("  %-18s%4.0f%6.1f%7.0f%16.3f%9.0f%11.0f\n", x.name, x.v, x.i, x.mh, c*1e6, x.v/1.0, vmax/x.i)
	}
	fmt.Println("  load, 2 A running   surge   surge A   on a 10 A resistive contact")
	names := []string{"heater", "motor", "tungsten lamp"}
	for n, k := range []int{1, 6, 10} {
		surge := 2.0 * float64(k)
		verdict := "beyond rating"
		if surge <= 10 {
			verdict = "within rating"
		}
		fmt.Printf("  %-20s%4dx%10.0f   %s\n", names[n], k, surge, verdict)
	}
}
