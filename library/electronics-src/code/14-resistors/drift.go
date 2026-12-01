// Resistance against temperature, R(T) = R0 (1 + alpha (T - 25 C)), and what it does to a 1:1
// divider. Separate parts may drift in opposite directions; the parts of a network drift together, so
// only their difference, the tracking, moves the ratio. Then the voltage coefficient, and a
// worst-case budget of tolerance, temperature and life drift for three kinds of part.
package main

import "fmt"

// Resistance at t C of a part that is r0 at 25 C, with a tempco in ppm per C.
func rAt(r0, ppm, t float64) float64 {
	change := ppm * 1e-6 * (t - 25)
	return r0 * (1 + change)
}

func main() {
	fmt.Print("10 kohm at 100 ppm/C:")
	temps := []int{-40, 25, 85, 125}
	for i, t := range temps {
		end := ","
		if i == 3 {
			end = "\n"
		}
		fmt.Printf(" %d C %.1f ohm%s", t, rAt(10e3, 100, float64(t)), end)
	}
	labels := []string{"separate parts, +100 and -100 ppm/C", "thin-film network, 25 ppm/C tracking to 2",
		"foil network, 2 ppm/C tracking to 0.4"}
	tops := []float64{100, 25, 2}
	bottoms := []float64{-100, 23, 1.6}
	for k, label := range labels {
		fmt.Printf("%s:\n", label)
		for _, t := range []int{-40, 85} {
			upper, lower := rAt(10e3, tops[k], float64(t)), rAt(10e3, bottoms[k], float64(t))
			ratio := lower / (upper + lower)
			fmt.Printf("  at %3d C the 1:1 divider gives %.6f, %.1f ppm off\n", t, ratio, (ratio-0.5)/0.5*1e6)
		}
	}
	for _, volts := range []int{50, 200} {
		fmt.Printf("5 ppm/V with %d V across it: %.3f%% lower\n", volts, 5e-6*float64(volts)*100)
	}
	fmt.Println("worst case from -40 to 85 C, the 65 C furthest from 25 C:")
	kinds := []string{"thick film", "thin film", "metal foil"}
	tols := []float64{1.0, 0.1, 0.01}
	ppms := []float64{100, 25, 2}
	lives := []float64{1.0, 0.25, 0.02}
	for k, kind := range kinds {
		swing := ppms[k] * 1e-6 * 65 * 100
		total := tols[k] + swing
		total = total + lives[k]
		fmt.Printf("  %-10s: %.2f%% tolerance + %.4f%% temperature + %.2f%% life = %.4f%%\n", kind, tols[k], swing,
			lives[k], total)
	}
}
