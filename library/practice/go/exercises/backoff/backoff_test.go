package backoff

import "testing"

func TestDelayMs(t *testing.T) {
	if got := DelayMs(100, 1000, 3); got != 800 {
		t.Fatalf("got %d want 800", got)
	}
	if got := DelayMs(100, 1000, 5); got != 1000 {
		t.Fatalf("got %d want 1000", got)
	}
}
