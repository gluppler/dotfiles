// Feeding a display. A frame is width x height pixels of b bits, and redrawing it f times a second takes
// w h b f bits per second. Small displays keep their own frame memory, take SPI and are sent only what changes;
// larger ones are streamed continuously, over parallel RGB, LVDS, MIPI DSI or HDMI, with blanking time between
// lines and frames that this program takes as 25 %. MIPI DSI carries up to four lanes, each here at 1 Gb/s.
package main

import (
	"fmt"
	"math"
)

func main() {
	fmt.Println("  display               pixels    bits   frame KiB   SPI MHz for 30 fps   fps on 40 MHz SPI")
	panels := []struct {
		name    string
		w, h, b int
	}{{"0.96 in OLED, mono", 128, 64, 1}, {"1.3 in TFT, RGB565", 240, 240, 16}, {"2.8 in TFT, RGB565", 320, 240, 16},
		{"4.3 in TFT, RGB888", 480, 272, 24}, {"7 in TFT, RGB888", 800, 480, 24}}
	for _, x := range panels {
		bits := float64(x.w * x.h * x.b)
		size := fmt.Sprintf("%dx%d", x.w, x.h)
		fmt.Printf("  %-20s%9s%6d%12.1f%21.1f%20.1f\n", x.name, size, x.b, bits/8/1024, bits*30/1e6, 40e6/bits)
	}
	fmt.Println("streamed at 60 fps, RGB888, 25 % blanking")
	fmt.Println("  resolution   pixel clock MHz    Gb/s   DSI lanes")
	for _, x := range [][2]int{{800, 480}, {1280, 720}, {1920, 1080}, {2560, 1440}, {3840, 2160}} {
		clock := float64(x[0]*x[1]) * 60 * 1.25
		gbps := clock * 24 / 1e9
		lanes := int(math.Ceil(gbps))
		note := ""
		if lanes > 4 {
			note = "   beyond four: compress or use eDP"
		}
		size := fmt.Sprintf("%dx%d", x[0], x[1])
		fmt.Printf("  %-12s%16.2f%8.3f%12d%s\n", size, clock/1e6, gbps, lanes, note)
	}
}
