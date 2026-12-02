// A Tildagon hexpansion's EEPROM header: 32 bytes, little-endian, the last a checksum of 0x55
// and bytes 1 to 30. Built field by field, checked against the example in the documentation,
// read back, and shown catching a corrupted byte.
package main

import (
	"fmt"
	"strings"
)

var example = []byte{0x54, 0x48, 0x45, 0x58, 0x32, 0x30, 0x32, 0x34, 0x40, 0x00, 0x40, 0x00, 0x00, 0x00, 0x01, 0x00,
	0x55, 0xF0, 0x01, 0x00, 0x02, 0x00, 0x45, 0x58, 0x41, 0x4D, 0x50, 0x4C, 0x45, 0x00, 0x00, 0xEB}

// little is size bytes, least significant first.
func little(value uint32, size int) []byte {
	out := make([]byte, size)
	for k := range out {
		out[k] = byte(value >> (8 * k))
	}
	return out
}

func checksum(data []byte) byte {
	total := byte(0x55)
	for _, b := range data[1:31] {
		total ^= b
	}
	return total
}

func header(vid, pid uint32, name string, unique, offset, page, size uint32) []byte {
	data := []byte("THEX2024") // the magic
	data = append(data, little(offset, 2)...)
	data = append(data, little(page, 2)...)
	data = append(data, little(size, 4)...)
	data = append(data, little(vid, 2)...)
	data = append(data, little(pid, 2)...)
	data = append(data, little(unique, 2)...)
	for k := 0; k < 9; k++ { // the name, padded with zero bytes
		if k < len(name) {
			data = append(data, name[k])
		} else {
			data = append(data, 0)
		}
	}
	return append(data, checksum(data))
}

func field(data []byte, at, size int) uint32 {
	value := uint32(0)
	for k := 0; k < size; k++ {
		value |= uint32(data[at+k]) << (8 * k)
	}
	return value
}

func verdict(data []byte) string {
	if checksum(data) == data[31] {
		return "good"
	}
	return "corrupt"
}

func main() {
	data := header(0xF055, 0x0001, "EXAMPLE", 2, 64, 64, 0x10000)
	for _, row := range []int{0, 16} {
		parts := []string{}
		for _, b := range data[row : row+16] {
			parts = append(parts, fmt.Sprintf("%02x", b))
		}
		fmt.Println(strings.Join(parts, " "))
	}
	same := true
	for k := range data {
		same = same && data[k] == example[k]
	}
	if same {
		fmt.Println("the same 32 bytes as the example in the documentation")
	} else {
		fmt.Println("different from the documentation")
	}
	name := ""
	for _, b := range data[22:31] {
		if b == 0 {
			break
		}
		name += string(rune(b))
	}
	fmt.Printf("magic %s: pages of %d bytes from offset %d, %d bytes in all\n", string(data[:8]), field(data, 10, 2),
		field(data, 8, 2), field(data, 12, 4))
	fmt.Printf("vendor 0x%04x, product 0x%04x, unique %d, name %s, checksum 0x%02x: %s\n", field(data, 16, 2),
		field(data, 18, 2), field(data, 20, 2), name, data[31], verdict(data))
	data[20] ^= 1 // one bit flipped in the unique ID
	fmt.Printf("with one bit of byte 20 flipped the checksum works out to 0x%02x against 0x%02x: %s\n", checksum(data),
		data[31], verdict(data))
}
