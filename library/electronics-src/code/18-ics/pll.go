// Setting a PLL. The reference is divided by M, the VCO runs at N times that, and the output is the VCO
// divided by P: f_out = f_in N / (M P). The comparison frequency f_in / M and the VCO each have a working
// range, so the search tries every M, N and P that keeps both in range and keeps the closest output. Ties go
// to the smallest M: the highest comparison frequency gives the least jitter. All in whole kilohertz.
package main

import "fmt"

func main() {
	fin := int64(25000)
	fmt.Println("25 MHz crystal; f_in / M from 1 to 2 MHz, VCO from 100 to 432 MHz, P = 2, 4, 6 or 8")
	for _, target := range []int64{168000, 180000, 100000, 72000, 133000, 147456} {
		var berr, bm, bn, bp int64
		found := false
		for m := int64(2); m < 64; m++ {
			if fin < 1000*m || fin > 2000*m {
				continue
			}
			for n := int64(50); n < 433; n++ {
				if fin*n < 100000*m || fin*n > 432000*m {
					continue
				}
				for p := int64(2); p <= 8; p += 2 {
					err := fin*n - target*m*p
					if err < 0 {
						err = -err
					}
					if !found || err*bm*bp < berr*m*p {
						found, berr, bm, bn, bp = true, err, m, n, p
					}
				}
			}
		}
		out := float64(fin) * 1000.0 * float64(bn) / float64(bm*bp)
		ppm := (out - float64(target)*1000.0) / (float64(target) * 1000.0) * 1e6
		fmt.Printf("  %8.3f MHz: M %2d, N %3d, P %d: VCO %8.3f MHz, out %10.6f MHz, %8.1f ppm\n", float64(target)/1000,
			bm, bn, bp, float64(fin)/1000.0*float64(bn)/float64(bm), out/1e6, ppm)
	}
}
