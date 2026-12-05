package workerpool

import "testing"

func TestSumSquares(t *testing.T) {
	if got := SumSquares([]int{1, 2, 3, 4}, 2); got != 30 {
		t.Fatalf("got %d want 30", got)
	}
}
