// A one-variable Kalman filter on noisy readings of a slowly drifting value, as in the
// figure: the estimate, its variance and gain, the gain it settles to, and a larger Q.
package main

import (
	"fmt"
	"math"
)

var seed uint64 = 5

func uniform() float64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return float64(seed) / 2147483648
}

// noise is roughly normal, with a standard deviation of 1: three uniform numbers added.
func noise() float64 {
	total := uniform()
	total += uniform()
	total += uniform()
	return (total - 1.5) * 2
}

// kalman gives the estimate, its variance and the gain after each reading.
func kalman(readings []float64, q, r float64) [][3]float64 {
	x, p := 0.0, 1000.0
	out := [][3]float64{}
	for _, z := range readings {
		p += q           // predict: the value may have drifted
		k := p / (p + r) // gain: how far to trust the new reading
		x += k * (z - x) // update: move towards it
		p *= 1 - k       // and become more certain
		out = append(out, [3]float64{x, p, k})
	}
	return out
}

func main() {
	truth, readings := make([]float64, 120), make([]float64, 120)
	for n := range truth {
		truth[n] = 20 + 0.02*float64(n)
		readings[n] = truth[n] + noise()
	}
	slow, fast := kalman(readings, 0.01, 1.0), kalman(readings, 0.1, 1.0)
	// With R = 1, P after each update equals K, so the table shows the spread sqrt(P) instead.
	fmt.Println("                     Q = 0.01                   Q = 0.1")
	fmt.Println("  n  truth reading   estimate  sqrt P       K   estimate  sqrt P       K")
	for _, n := range []int{0, 1, 2, 4, 9, 19, 39, 79, 119} {
		fmt.Printf("%3d %6.2f %7.2f   %8.3f %7.3f %7.4f   %8.3f %7.3f %7.4f\n", n, truth[n], readings[n], slow[n][0],
			math.Sqrt(slow[n][1]), slow[n][2], fast[n][0], math.Sqrt(fast[n][1]), fast[n][2])
	}
	raw := 0.0
	for n := 60; n < 120; n++ {
		raw += (readings[n] - truth[n]) * (readings[n] - truth[n])
	}
	fmt.Printf("readings: %.3f RMS off over the last 60\n", math.Sqrt(raw/60))
	for j, results := range [][][3]float64{slow, fast} {
		q := []float64{0.01, 0.1}[j]
		pm := (q + math.Sqrt(q*q+4*q*1.0)) / 2 // P^- once settled, from P^- = P^- R / (P^- + R) + Q
		e := 0.0
		for n := 60; n < 120; n++ {
			e += (results[n][0] - truth[n]) * (results[n][0] - truth[n])
		}
		fmt.Printf("Q = %.2f: K settles to %.4f, and (Q + sqrt(Q^2 + 4 Q R)) / 2 = P^- gives %.4f; %.3f RMS off over the last 60\n",
			q, results[119][2], pm/(pm+1.0), math.Sqrt(e/60))
	}
}
