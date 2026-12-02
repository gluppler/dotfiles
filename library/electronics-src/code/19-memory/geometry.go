// A DRAM chip is banks of rows of columns, each column as wide as the chip's data pins: capacity = bank groups x
// banks x rows x columns x width. A module puts enough chips side by side to fill a 64-bit bus, a rank, and may
// add a second rank or a ninth chip per rank for ECC. The memory controller splits each physical address into
// column, bank group, bank and row bits. This mapping puts the bank-group bits just above one 64-byte burst,
// so consecutive cache lines go to different bank groups and can overlap. The Verilog module addrmap is the
// hardware: pure wiring that slices the address.
package main

import "fmt"

func main() {
	names := []string{"DDR4 8 Gb x4", "DDR4 8 Gb x8", "DDR4 8 Gb x16", "DDR5 16 Gb x8", "LPDDR4 8 Gb channel"}
	spec := [][5]int64{{4, 4, 131072, 1024, 4}, {4, 4, 65536, 1024, 8}, {2, 4, 65536, 1024, 16},
		{8, 4, 65536, 1024, 8}, {1, 8, 65536, 1024, 16}}
	fmt.Println("chip                  groups  banks    rows  columns  width  capacity")
	for i, s := range spec {
		bits := s[0] * s[1] * s[2] * s[3] * s[4]
		fmt.Printf("%-20s%8d%7d%8d%9d%7d%7d Gb\n", names[i], s[0], s[1], s[2], s[3], s[4], bits>>30)
	}
	fmt.Println("DDR4 modules on a 64-bit bus:")
	for _, m := range [][3]int{{8, 8, 1}, {8, 8, 2}, {8, 16, 1}, {8, 4, 2}, {16, 8, 2}} {
		gb, width, ranks := m[0], m[1], m[2]
		per, ecc := 64/width, (64+8+width-1)/width
		words := "two ranks"
		if ranks == 1 {
			words = "one rank"
		}
		fmt.Printf("  %s of %d Gb x%d: %d chips per rank, %d with ECC, %d GB\n", words, gb, width, per, ecc,
			ranks*per*gb/8)
	}
	fmt.Println("address        row  bank  group  column  byte")
	for _, a := range []uint64{0x0, 0x40, 0x80, 0xC0, 0x100, 0x8000, 0x20000, 0x123456789} {
		byt, col := a&7, (a>>3&7)|(a>>8&127)<<3
		group, bank, row := a>>6&3, a>>15&3, a>>17&65535
		fmt.Printf("0x%09x %6d%6d%7d%8d%6d\n", a, row, bank, group, col, byt)
	}
}
