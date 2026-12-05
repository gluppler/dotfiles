package tlvparse

import "testing"

func TestFirstValue(t *testing.T) {
	tag, val, ok := FirstValue([]byte{0x02, 0x03, 'a', 'b', 'c'})
	if !ok || tag != 0x02 || string(val) != "abc" {
		t.Fatalf("unexpected parse: ok=%v tag=%d val=%q", ok, tag, val)
	}
}
