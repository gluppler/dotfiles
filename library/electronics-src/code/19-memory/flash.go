// Flash keeps a bit as charge trapped above a transistor's channel, which shifts the threshold voltage at
// which the transistor turns on. Storing n bits in a cell needs 2^n threshold states in the same window, so the
// spacing between states shrinks as window / (2^n - 1); each extra bit needs more read references, slower and
// more careful programming, and tolerates fewer erase cycles. A drive's endurance, in terabytes written, is
// capacity x erase cycles / write amplification. Drives hide spare blocks: a "1 TB" drive built from 1024 GiB of
// flash keeps the difference for its own use.
package main

import "fmt"

func main() {
	names := []string{"SLC", "MLC", "TLC", "QLC"}
	cycles := []int{100000, 10000, 3000, 1000}
	window := 6.0
	fmt.Printf("threshold window %.1f V\n", window)
	fmt.Println("cell  bits  states  read references  spacing mV  erase cycles")
	for i, name := range names {
		states := 1 << (i + 1)
		fmt.Printf("%-4s%6d%8d%17d%12.0f%14d\n", name, i+1, states, states-1, window/float64(states-1)*1000, cycles[i])
	}
	capacity, waf, daily := 1000, 2.0, 50
	fmt.Printf("a %d GB drive, write amplification %.1f, %d GB written a day\n", capacity, waf, daily)
	fmt.Println("cell  TB written  years  drive writes per day over 5 years")
	for i, name := range names {
		tbw := float64(capacity) * float64(cycles[i]) / waf / 1000
		fmt.Printf("%-4s%12.0f%7.1f%12.2f\n", name, tbw, tbw*1000/float64(daily)/365,
			tbw/(float64(capacity)/1000*365*5))
	}
	sd, card := 32, 1000
	waf = 10.0
	written := float64(sd*card) / waf
	fmt.Printf("a %d GB TLC card, %d cycles, small random writes amplified %.0f times: %.0f GB in all\n", sd, card, waf,
		written)
	for _, day := range []float64{1, 10} {
		fmt.Printf("  %.0f GB a day: %.0f days, %.1f years\n", day, written/day, written/day/365)
	}
	raw := 1024 * 1073741824.0 / 1e9
	fmt.Printf("1024 GiB of flash = %.1f GB; sold as 1000 GB, it keeps %.2f %% spare\n", raw, (raw-1000)/1000*100)
}
