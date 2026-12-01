// A DRAM cell is a capacitor Cs behind one transistor. Reading joins it to a bit line of capacitance Cb that was
// precharged to VDD/2, and the charge shares: the bit line moves by (V_cell - VDD/2) Cs / (Cs + Cb), about a tenth
// of a volt, which a sense amplifier detects and then drives to the full level, writing the cell back. Leakage
// drains a stored 1, so every row must be refreshed before its signal falls below what the sense amplifier can
// trust. A DDR4 chip refreshes all its rows with 8192 commands every 64 ms, one each tREFI, and each takes tRFC,
// during which the chip can do nothing else; above 85 C leakage is faster and the rate doubles.
package main

import "fmt"

func main() {
	vdd, cs := 1.2, 25.0
	fmt.Printf("cell %.0f fF, VDD %.1f V, bit line precharged to %.1f V\n", cs, vdd, vdd/2)
	fmt.Println("  bit line / cell   signal for a 1, mV")
	for _, ratio := range []int{2, 4, 6, 10} {
		fmt.Printf("%9d%18.1f\n", ratio, (vdd-vdd/2)/float64(1+ratio)*1000)
	}
	need, ratio := 0.040, 4
	vmin := vdd/2 + need*float64(1+ratio)
	q := cs * (vdd - vmin)
	fmt.Printf("a sense amplifier needing %.0f mV with a %d:1 bit line accepts a cell down to %.2f V: %.1f fC may leak\n",
		need*1000, ratio, vmin, q)
	fmt.Println("  leakage fA   retention ms")
	for _, leak := range []int{1, 10, 50, 150} {
		fmt.Printf("%10d%15.1f\n", leak, q/float64(leak)*1000)
	}
	base := q / 150 * 1000
	fmt.Printf("the 150 fA cell, leakage doubling each 10 C: %.1f ms at 75 C, %.1f ms at 85 C, %.1f ms at 95 C\n",
		base*2.0, base, base/2.0)
	fmt.Println("refresh: 8192 commands per window; a 65536-row bank refreshes 8 rows each time")
	fmt.Println("  chip          window ms  tREFI ns  tRFC ns  busy %  busy above 85 C, %")
	names := []string{"DDR4 4 Gb", "DDR4 8 Gb", "DDR4 16 Gb", "DDR5 16 Gb", "DDR5 32 Gb"}
	windows := []int{64, 64, 64, 32, 32}
	trfcs := []int{260, 350, 550, 295, 410}
	for i, name := range names {
		trefi := float64(windows[i]) * 1e6 / 8192
		trfc := float64(trfcs[i])
		fmt.Printf("  %-12s%10d%10.3f%9d%8.2f%12.2f\n", name, windows[i], trefi, trfcs[i], trfc/trefi*100,
			trfc/(trefi/2)*100)
	}
}
