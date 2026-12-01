// Noise margins of four logic families, and which family can safely drive which.
package main

import (
	"fmt"
	"strings"
)

// family holds levels in millivolts.
type family struct {
	name, short                 string
	supply, vil, vih, vol, voh int
}

var families = []family{
	{"TTL (74LS), 5 V", "74LS", 5000, 800, 2000, 500, 2700},
	{"CMOS (74HC), 5 V", "74HC", 5000, 1500, 3500, 100, 4400},
	{"LVCMOS, 3.3 V", "3.3V", 3300, 800, 2000, 400, 2400},
	{"LVCMOS, 1.8 V", "1.8V", 1800, 630, 1170, 450, 1350},
}

func main() {
	for _, f := range families {
		fmt.Printf("%-16s: NM_H = V_OH - V_IH = %4d mV, NM_L = V_IL - V_OL = %4d mV\n", f.name, f.voh-f.vih, f.vil-f.vol)
	}
	fmt.Println("over: a higher supply than the input's; no: the levels do not meet")
	for _, out := range families {
		words := []string{}
		for _, in := range families {
			word := "no"
			if out.supply > in.supply {
				word = "over"
			} else if out.voh >= in.vih && out.vol <= in.vil {
				word = "ok"
			}
			words = append(words, in.short+" "+word)
		}
		fmt.Printf("%s drives: %s\n", out.short, strings.Join(words, ", "))
	}
}
