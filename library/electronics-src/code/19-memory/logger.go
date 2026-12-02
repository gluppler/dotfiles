// Small non-volatile memories for a data logger that stores a 16-byte record every 10 seconds for 10 years. An
// EEPROM byte survives about a million writes, so rewriting one place wears it out in months; a ring of slots
// divides the wear by the number of slots. A microcontroller's flash is erased a page at a time and lasts about
// 10000 cycles, so it needs more room again. An EEPROM write also takes about 5 ms after the bytes arrive, and the
// supply must hold up until it ends: C = I t / dV. FRAM writes at bus speed with no wait and lasts 10^14 writes.
package main

import "fmt"

func main() {
	period, years, record := 10, 10, 16
	records := years * 365 * 86400 / period
	fmt.Printf("%d records of %d bytes in %d years\n", records, record, years)
	cycles := 1000000
	fmt.Printf("EEPROM, %d writes: one fixed place lasts %.1f days\n", cycles, float64(cycles*period)/86400)
	slots := (records + cycles - 1) / cycles
	fmt.Printf("  a ring needs %d slots (%d bytes); in a 64 KiB part each of 4096 slots is written %.1f times\n", slots,
		slots*record, float64(records)/4096)
	page, erases := 2048, 10000
	per := page / record
	pages := (records/per + erases - 1) / erases
	fmt.Printf("microcontroller flash, %d-byte pages of %d records, %d erases: %d erasures, %d pages (%d KiB)\n", page,
		per, erases, records/per, pages, pages*page/1024)
	fmt.Printf("FRAM, 10^14 writes: one fixed place lasts %.0f years\n", 1e14*float64(period)/(365*86400))
	bus := float64((1+2+record)*9) / 400e3 * 1e6
	eeprom := bus + 5000
	fram := float64((1+2+record)*8) / 20e6 * 1e6
	fmt.Printf("EEPROM over I2C at 400 kHz: %.1f us on the bus + 5000 us writing = %.1f us\n", bus, eeprom)
	fmt.Printf("FRAM over SPI at 20 MHz: %.1f us, finished when the last bit arrives\n", fram)
	current, drop, vdd := 3e-3, 0.8, 3.3
	fmt.Printf("hold-up to finish a write at %.0f mA, %.1f V falling to %.1f V:\n", current*1000, vdd, vdd-drop)
	fmt.Printf("  EEPROM %.1f uF, %.1f uJ per record\n", current*eeprom/drop, current*vdd*eeprom)
	fmt.Printf("  FRAM   %.1f nF, %.3f uJ per record\n", current*fram/drop*1000, current*vdd*fram)
}
