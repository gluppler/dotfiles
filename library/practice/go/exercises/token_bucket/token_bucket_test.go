package tokenbucket

import "testing"

func TestBucket(t *testing.T) {
	b := New(2)
	if !b.Allow() || !b.Allow() || b.Allow() {
		t.Fatal("expected two allowed then reject")
	}
}
