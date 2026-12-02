// How hot a chip runs. On a board in still air, T_J = T_A + theta_JA P, where theta_JA was measured on a
// standard test board and only approximates yours. Measured from the top of a running package,
// T_J = T_T + psi_JT P: psi_JT is small because most of the heat leaves through the board, not the top, so
// using theta_JC there overstates the junction temperature. With a heatsink the path is
// theta_JC + theta_CS + theta_SA.
package main

import "fmt"

func main() {
	names := []string{"SOT-23-5", "SOIC-8", "TSSOP-20", "LQFP-64", "QFN-32, pad soldered, vias", "BGA-256"}
	thetas := []float64{200.0, 120.0, 85.0, 50.0, 30.0, 22.0}
	ta, tmax := 50.0, 125.0
	fmt.Println("junction temperature in 50 C air; limit 125 C")
	fmt.Println("  package                       theta_JA    0.5 W    1.5 W   most power")
	for i, name := range names {
		row := fmt.Sprintf("  %-28s%6.0f C/W", name, thetas[i])
		for _, watts := range []float64{0.5, 1.5} {
			tj := ta + thetas[i]*watts
			if tj <= tmax {
				row += fmt.Sprintf(" %6.1f C", tj)
			} else {
				row += "  too hot"
			}
		}
		fmt.Printf("%s %7.2f W\n", row, (tmax-ta)/thetas[i])
	}
	tt, psi, thetajc, watts := 71.0, 0.6, 8.0, 2.5
	fmt.Printf("top of a BGA at %.1f C losing %.1f W: junction %.1f C with psi_JT %.1f; wrongly %.1f C with theta_JC %.0f\n",
		tt, watts, tt+psi*watts, psi, tt+thetajc*watts, thetajc)
	jc, cs, sa, w, air := 3.0, 0.4, 8.0, 6.0, 40.0
	fmt.Printf("6 W processor with a heatsink in 40 C air: %.1f C; with a fan making theta_SA 3 C/W: %.1f C\n",
		air+w*(jc+cs+sa), air+w*(jc+cs+3.0))
}
