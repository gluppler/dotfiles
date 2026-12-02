// SPI: the four modes, and one byte exchanged in mode 0. Each clock the controller sends a bit
// on MOSI as the device sends one on MISO, so the two shift registers swap their contents.
package main

import "fmt"

func main() {
	for mode := 0; mode < 4; mode++ {
		cpol, cpha := mode>>1, mode&1
		edge := "falling"
		if cpol == cpha {
			edge = "rising"
		}
		idles, which := "low", "first"
		if cpol == 1 {
			idles = "high"
		}
		if cpha == 1 {
			which = "second"
		}
		fmt.Printf("mode %d: CPOL %d, CPHA %d: the clock idles %s, data is sampled on the %s edge, %s\n", mode, cpol, cpha,
			idles, which, edge)
	}
	controller, device := 0xA5, 0x3C
	fmt.Printf("before: controller %08b, device %08b\n", controller, device)
	for k := 0; k < 8; k++ {
		mosi, miso := controller>>7, device>>7 // most significant bit first
		controller = (controller<<1 | miso) & 255
		device = (device<<1 | mosi) & 255
		fmt.Printf("clock %d: MOSI %d, MISO %d: controller %08b, device %08b\n", k+1, mosi, miso, controller, device)
	}
	bitsPerByte, clock := 8.0, 10e6
	fmt.Printf("at 10 MHz a byte takes %.1f us, %.2f MB/s at most\n", bitsPerByte/clock*1e6, clock/bitsPerByte/1e6)
}
