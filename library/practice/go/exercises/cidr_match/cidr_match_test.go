package cidrmatch

import "testing"

func TestInSubnet(t *testing.T) {
	if !InSubnet("10.0.0.0/24", "10.0.0.42") {
		t.Fatal("expected 10.0.0.42 in 10.0.0.0/24")
	}
	if InSubnet("10.0.0.0/24", "10.0.1.1") {
		t.Fatal("unexpected match outside prefix")
	}
}
