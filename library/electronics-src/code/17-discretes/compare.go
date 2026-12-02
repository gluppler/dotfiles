// Which switch for 400 V? A MOSFET in conduction is a resistance, so its drop grows with current, and a
// high-voltage silicon MOSFET's resistance is large and doubles or more when hot. An IGBT behaves like a
// fixed drop and a small resistance, V0 + r I, as a diode does. Below the current I = V0 / (R - r) the
// MOSFET loses less; above it, the IGBT. A silicon carbide MOSFET moves that crossing far up.
package main

import "fmt"

func main() {
	v0, r := 0.8, 0.032             // 650 V IGBT, hot
	si, sic := 0.099*2.2, 0.045*1.4 // 650 V MOSFETs, 25 C resistance times their rise at 125 C
	fmt.Printf("hot resistances: silicon superjunction %.0f mOhm, silicon carbide %.0f mOhm; IGBT %.1f V + %.0f mOhm\n",
		si*1000, sic*1000, v0, r*1000)
	fmt.Printf("the IGBT drops less above %.1f A against silicon, %.1f A against SiC\n", v0/(si-r), v0/(sic-r))
	fmt.Println("    A    drop: Si     SiC   IGBT     loss: Si     SiC    IGBT   least")
	for _, amps := range []float64{3.0, 6.0, 12.0, 24.0, 50.0} {
		ds, dc, di := amps*si, amps*sic, v0+r*amps
		least := "IGBT"
		if ds <= dc && ds <= di {
			least = "Si"
		} else if dc <= di {
			least = "SiC"
		}
		fmt.Printf("%5.0f %12.2f %7.2f %6.2f %13.1f %7.1f %7.1f   %s\n", amps, ds, dc, di, amps*ds, amps*dc, amps*di, least)
	}
}
