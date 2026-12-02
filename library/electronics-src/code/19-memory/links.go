// How fast storage can move data. A link's payload rate is lanes x line rate x coding efficiency: 8b/10b coding
// spends 10 line bits on every 8 data bits, 128b/130b only 130 on 128, and parallel buses such as SD and eMMC
// spend nothing. Little's law ties throughput to waiting: operations per second = operations in flight /
// latency, so a fast drive only reaches its rating when many requests are queued at once, and a single thread
// reading one 4 KiB block at a time sees a fraction of it.
package main

import "fmt"

func main() {
	names := []string{"SD UHS-I, SDR104", "eMMC HS400", "SATA III", "USB 3.2 Gen 2", "UFS 3.1, HS-G4", "PCIe 3.0 x4",
		"PCIe 4.0 x4", "PCIe 5.0 x4"}
	codings := []string{"none", "none", "8b/10b", "128b/132b", "8b/10b", "128b/130b", "128b/130b", "128b/130b"}
	lanes := []float64{4, 8, 1, 1, 2, 4, 4, 4}
	nums := []float64{1, 1, 8, 128, 8, 128, 128, 128}
	dens := []float64{1, 1, 10, 132, 10, 130, 130, 130}
	rates := []float64{0.208, 0.4, 6.0, 10.0, 11.6, 8.0, 16.0, 32.0}
	fmt.Println("link                        lanes  Gb/s per lane  coding    MB/s")
	for i, name := range names {
		fmt.Printf("%-28s%5.0f%15.3f  %-9s%7.0f\n", name, lanes[i], rates[i], codings[i],
			lanes[i]*rates[i]*nums[i]/dens[i]*1000/8)
	}
	block, latency, most := 4096.0, 80e-6, 800000.0
	fmt.Printf("NVMe drive, 4 KiB random reads, %.0f us each, at most %.0f per second\n", latency*1e6, most)
	fmt.Println("  in flight  reads per second    MB/s  latency us")
	for _, depth := range []float64{1, 4, 16, 32, 64, 128} {
		iops := depth / latency
		if iops > most {
			iops = most
		}
		fmt.Printf("%11.0f%18.0f%8.1f%12.1f\n", depth, iops, iops*block/1e6, depth/iops*1e6)
	}
	card := 2e-3
	fmt.Printf("SD card, %.0f ms per 4 KiB read, one at a time: %.0f reads per second, %.2f MB/s\n", card*1000, 1/card,
		block/card/1e6)
}
