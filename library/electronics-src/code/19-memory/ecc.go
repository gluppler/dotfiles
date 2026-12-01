// A SEC-DED Hamming code: single error correcting, double error detecting. Eight data bits sit at positions 3, 5,
// 6, 7, 9, 10, 11 and 12 of a codeword; the check bit at position 1, 2, 4 or 8 makes even the parity of every
// position with that bit set in its number. On reading, the XOR of the numbers of all positions holding a 1 is
// the syndrome: zero if nothing changed, otherwise the number of the flipped bit. An overall parity bit at
// position 0 tells one error (parity wrong) from two (parity right, syndrome not zero), which can be detected
// but not corrected. A k-bit word needs r check bits with 2^r >= k + r + 1, plus the parity bit. The Verilog
// modules secded_enc and secded_dec are the hardware: XOR trees.
package main

import "fmt"

var data = []uint{3, 5, 6, 7, 9, 10, 11, 12}

func encode(d uint) uint {
	c := uint(0)
	for k, pos := range data {
		if d>>k&1 == 1 {
			c |= 1 << pos
		}
	}
	for p := uint(1); p <= 8; p <<= 1 {
		bit := uint(0)
		for i := uint(1); i < 13; i++ {
			if i&p != 0 && c>>i&1 == 1 {
				bit ^= 1
			}
		}
		c |= bit << p
	}
	bit := uint(0)
	for i := uint(1); i < 13; i++ {
		bit ^= c >> i & 1
	}
	return c | bit
}

func decode(c uint) (uint, uint, uint, string) {
	s, parity := uint(0), uint(0)
	for i := uint(0); i < 13; i++ {
		if c>>i&1 == 1 {
			parity ^= 1
			s ^= i
		}
	}
	status := "ok"
	if parity == 1 && s <= 12 {
		c ^= 1 << s
		status = fmt.Sprintf("corrected bit %d", s)
	} else if parity == 1 {
		status = "uncorrectable"
	} else if s != 0 {
		status = "double error"
	}
	d := uint(0)
	for k, pos := range data {
		d |= (c >> pos & 1) << k
	}
	return d, s, parity, status
}

func main() {
	code := encode(0xA5)
	fmt.Printf("data a5 -> codeword %013b (bit 12 on the left)\n", code)
	fmt.Println("change                 codeword       syndrome  parity  result")
	names := []string{"none", "bit 0, the parity bit", "bit 3, data bit 0", "bit 8, a check bit", "bit 12, data bit 7",
		"bits 3 and 5", "bits 1 and 2"}
	flips := []uint{0, 1, 1 << 3, 1 << 8, 1 << 12, 1<<3 | 1<<5, 1<<1 | 1<<2}
	for n, name := range names {
		d, s, parity, status := decode(code ^ flips[n])
		fmt.Printf("%-23s%013b%10d%8d  %s, data %02x\n", name, code^flips[n], s, parity, status, d)
	}
	fixed, caught := 0, 0
	for d := uint(0); d < 256; d++ {
		c := encode(d)
		for i := uint(0); i < 13; i++ {
			if got, _, _, _ := decode(c ^ 1<<i); got == d {
				fixed++
			}
			for j := i + 1; j < 13; j++ {
				if _, _, _, status := decode(c ^ 1<<i ^ 1<<j); status == "double error" {
					caught++
				}
			}
		}
	}
	fmt.Printf("all 256 bytes: %d of %d single errors corrected, %d of %d double errors detected\n", fixed, 256*13, caught,
		256*78)
	fmt.Println("data bits  check bits  codeword  overhead %")
	for k := 8; k <= 256; k *= 2 {
		r := 1
		for 1<<r < k+r+1 {
			r++
		}
		fmt.Printf("%9d%12d%10d%12.1f\n", k, r+1, k+r+1, float64(r+1)*100/float64(k))
	}
}
