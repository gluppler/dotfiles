// The fastest clock between two flip-flops, and the hold-time check.
package main

import "fmt"

func main() {
	tCq, tSu := 5.0, 2.0 // ns: clock to output, and setup time
	for _, tPd := range []float64{3.0, 8.0, 20.0, 43.0} {
		period := tCq + tPd + tSu
		fmt.Printf("logic delay %4.1f ns: period at least %4.1f ns, f_max %6.1f MHz\n", tPd, period, 1e3/period)
	}
	cases := []struct {
		name             string
		cq, pdMin, hold float64
	}{
		{"slow flip-flops", 5.0, 0.0, 1.0},
		{"fast flip-flops, a wire between", 0.3, 0.0, 0.5},
		{"the same with a buffer added", 0.3, 0.4, 0.5},
	}
	for _, c := range cases {
		verdict := "violated"
		if c.cq+c.pdMin >= c.hold {
			verdict = "met"
		}
		fmt.Printf("%s: t_cq + t_pd,min = %.1f ns against t_h %.1f ns, hold %s\n", c.name, c.cq+c.pdMin, c.hold, verdict)
	}
}
