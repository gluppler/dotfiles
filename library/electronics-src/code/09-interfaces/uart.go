// UART timing: bit time and throughput, the baud-rate divisor from a 16 MHz clock and the
// error it leaves, how far a receiver drifts by the stop bit, and the frame for the letter A.
package main

import "fmt"

func main() {
	fClk := 16e6
	fmt.Println("   baud   bit time  bytes/s  divisor  actual baud   error")
	for _, baud := range []int{9600, 19200, 57600, 115200, 1000000} {
		divisor := int(fClk/float64(16*baud) + 0.5) // the nearest whole divisor, with 16 samples a bit
		actual := fClk / float64(16*divisor)
		b := float64(baud)
		errorPercent := (actual - b) / b * 100
		fmt.Printf("%7d %7.2f us  %7.0f  %7d  %11.1f  %5.2f%%\n", baud, 1e6/b, b/10, divisor, actual, errorPercent)
	}
	for _, e := range []float64{0.16, 2.0, 3.55} {
		fmt.Printf("%.2f%% off: by the middle of the stop bit the receiver samples %.3f bits from where it should\n",
			e, 9.5*e/100)
	}
	half, bits := 0.5, 9.5
	fmt.Printf("at %.2f%% the sample leaves the stop bit altogether; edge detection and noise use up much of that\n",
		half/bits*100)
	frame := []int{0} // start, D0 to D7, stop
	for k := 0; k < 8; k++ {
		frame = append(frame, (0x41>>k)&1)
	}
	frame = append(frame, 1)
	data := ""
	for _, b := range frame[1:9] {
		data += fmt.Sprint(b)
	}
	frameBits, baud := 10.0, 115200.0
	fmt.Printf("0x41, the letter A, in 8N1 as sent: %d %s %d, %.1f us at 115200 baud\n", frame[0], data, frame[9],
		frameBits/baud*1e6)
}
