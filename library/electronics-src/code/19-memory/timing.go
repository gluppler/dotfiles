// DRAM speeds in cycles and in time. A DDR bus moves two transfers per clock, so the clock is half the transfer
// rate and CAS latency CL cycles take CL x 2000 / rate nanoseconds; peak bandwidth is rate x bus width / 8.
// Each generation doubled the rate while the latency in nanoseconds stayed near 14 ns. A read finds its row
// already open (a hit: CL plus the burst), the bank idle (tRCD + CL + burst) or another row open (tRP + tRCD +
// CL + burst). Random lines from one bank come no faster than one per row cycle, tRC.
package main

import "fmt"

func main() {
	ddr := []string{"DDR-400", "DDR2-800", "DDR3-1600", "DDR4-2400", "DDR4-3200", "DDR5-4800", "DDR5-6400"}
	rates := []int{400, 800, 1600, 2400, 3200, 4800, 6400}
	cls := []int{3, 5, 11, 17, 22, 40, 52}
	fmt.Println("part          clock MHz  CL  latency ns  bus bits  peak GB/s")
	for i, name := range ddr {
		fmt.Printf("%-12s%10d%5d%11.2f%10d%11.1f\n", name, rates[i]/2, cls[i], float64(cls[i])*2000/float64(rates[i]),
			64, float64(rates[i])*64/8000)
	}
	other := []string{"LPDDR4X", "LPDDR5", "GDDR6", "HBM2E", "HBM3"}
	what := []string{"phone, 4 channels", "phone, 4 channels", "graphics card, 8 chips", "accelerator, 4 stacks",
		"accelerator, 5 stacks"}
	gbps := []float64{4.266, 6.4, 16.0, 3.2, 6.4}
	pins := []int{16, 16, 32, 1024, 1024}
	count := []int{4, 4, 8, 4, 5}
	fmt.Println("other DRAMs   Gb/s per pin  pins  GB/s per device  in a system")
	for i, name := range other {
		each := gbps[i] * float64(pins[i]) / 8
		fmt.Printf("%-14s%12.3f%6d%17.1f  %.1f GB/s, %s\n", name, gbps[i], pins[i], each, each*float64(count[i]), what[i])
	}
	tck := 2000.0 / 3200
	cl, trcd, trp, burst := 22, 22, 22, 4
	fmt.Printf("DDR4-3200 22-22-22, clock period %.3f ns, burst of 8 = %d clocks\n", tck, burst)
	fmt.Printf("  row open (hit):        %3d clocks, %6.2f ns\n", cl+burst, float64(cl+burst)*tck)
	fmt.Printf("  bank idle (empty):     %3d clocks, %6.2f ns\n", trcd+cl+burst, float64(trcd+cl+burst)*tck)
	fmt.Printf("  other row open (miss): %3d clocks, %6.2f ns\n", trp+trcd+cl+burst, float64(trp+trcd+cl+burst)*tck)
	trc := 32.0 + float64(trp)*tck
	fmt.Printf("  one bank, random 64-byte lines: one per tRC = tRAS + tRP = %.2f ns, %.2f GB/s of the peak 25.6\n", trc,
		64/trc)
}
