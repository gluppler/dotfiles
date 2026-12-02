// Will one logic family drive another? A HIGH arrives safely when the driver's guaranteed VOH is at least the
// receiver's VIH, and a LOW when its VOL is at most the receiver's VIL. And the driver's highest output must not
// exceed what the receiver's inputs may take: a pin without 5 V tolerance may see only its own supply plus about
// 0.3 V. ok: works; noH or noL: that level is not guaranteed; OVER: the driver can damage the input.
package main

import "fmt"

type family struct {
	name, tag                      string
	voh, vol, vih, vil, top, limit float64
}

var fam = []family{
	{"74LS, 5 V", "LS", 2.7, 0.5, 2.0, 0.8, 3.5, 5.5},
	{"74HC, 5 V", "HC", 4.4, 0.33, 3.5, 1.5, 5.0, 5.5},
	{"74HCT, 5 V", "HCT", 4.4, 0.33, 2.0, 0.8, 5.0, 5.5},
	{"74LVC, 3.3 V", "LVC33", 2.4, 0.4, 2.0, 0.8, 3.3, 5.5},
	{"MCU pin, 3.3 V", "MCU33", 2.9, 0.4, 2.31, 0.99, 3.3, 3.6},
	{"74LVC, 1.8 V", "LVC18", 1.35, 0.45, 1.17, 0.63, 1.8, 5.5},
	{"SoC pin, 1.8 V", "SoC18", 1.35, 0.45, 1.17, 0.63, 1.8, 2.1},
}

func main() {
	fmt.Println("driver, down; receiver, across")
	head := fmt.Sprintf("%16s", "")
	for _, f := range fam {
		head += fmt.Sprintf("%7s", f.tag)
	}
	fmt.Println(head)
	good := 0
	for _, d := range fam {
		row := fmt.Sprintf("%-16s", d.name)
		for _, r := range fam {
			cell := "ok"
			if d.top > r.limit {
				cell = "OVER"
			} else if d.voh < r.vih {
				cell = "noH"
			} else if d.vol > r.vil {
				cell = "noL"
			} else {
				good++
			}
			row += fmt.Sprintf("%7s", cell)
		}
		fmt.Println(row)
	}
	fmt.Printf("%d of %d pairs work directly\n", good, len(fam)*len(fam))
	for _, pair := range [][2]int{{4, 1}, {4, 2}, {3, 4}, {6, 4}} {
		d, r := fam[pair[0]], fam[pair[1]]
		fmt.Printf("%s into %s: high margin %.2f V, low margin %.2f V\n", d.name, r.name, d.voh-r.vih, r.vil-d.vol)
	}
}
