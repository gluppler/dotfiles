// Choosing a fuse. A fuse carries its rating only in a laboratory at 25 C. Makers advise loading it to about
// 75 % of the rating, and less when it is hot; this program takes a typical loss of 0.25 % of the rating per degree
// above 25 C. The rating is the load divided by both factors, rounded up to the next standard value. Switching on
// a capacitive load draws a surge, and a fuse melts on I^2 t, the integral of the current squared: a capacitor C
// charged from V through a resistance R takes V^2 C / (2 R). To survive that surge many thousands of times the
// fuse's melting I^2 t should be about five times larger. A resettable PTC fuse trips when its own heating lifts it
// to its switching temperature, so its hold current falls as the square root of the margin left, 125 C here.
package main

import (
	"fmt"
	"math"
)

func main() {
	ratings := []float64{0.5, 0.63, 0.8, 1.0, 1.25, 1.6, 2.0, 2.5, 3.15, 4.0, 5.0, 6.3, 8.0, 10.0}
	fmt.Println("  load                  A   ambient C   factor   at least A   fuse A")
	loads := []struct {
		name    string
		amps    float64
		ambient int
	}{{"USB device", 0.5, 25}, {"12 V fan board", 1.2, 50}, {"motor driver", 3.0, 70}, {"LED strip in a lamp", 4.0, 85}}
	for _, x := range loads {
		factor := 0.75 * (1 - 0.0025*float64(x.ambient-25))
		least := x.amps / factor
		pick := 0.0
		for _, r := range ratings {
			if pick == 0.0 && r >= least {
				pick = r
			}
		}
		fmt.Printf("  %-20s%4.1f%12d%9.3f%13.3f%9.2f\n", x.name, x.amps, x.ambient, factor, least, pick)
	}
	fmt.Println("switching on a capacitor")
	fmt.Println("  capacitor uF    V   R ohm   peak A   tau us   I2t A2s   fuse I2t at least")
	caps := []struct {
		cuf  int
		v, r float64
	}{{100, 5.0, 0.5}, {470, 12.0, 0.2}, {1000, 24.0, 0.1}, {2200, 48.0, 0.05}}
	for _, x := range caps {
		c := float64(x.cuf) * 1e-6
		i2t := x.v * x.v * c / (2 * x.r)
		fmt.Printf("%14d%5.0f%8.2f%9.0f%9.0f%10.4f%20.4f\n", x.cuf, x.v, x.r, x.v/x.r, x.r*c*1e6, i2t, 5*i2t)
	}
	fmt.Println("a PTC fuse holding 1.10 A at 25 C, switching at 125 C; it trips at about twice its hold current")
	fmt.Println("  ambient C   hold A   trip A")
	for _, t := range []int{-20, 0, 25, 50, 70, 85} {
		hold := 1.10 * math.Sqrt(float64(125-t)/100)
		fmt.Printf("%11d%9.2f%9.2f\n", t, hold, 2*hold)
	}
}
