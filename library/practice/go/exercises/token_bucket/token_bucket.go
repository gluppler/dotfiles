// I AM NOT DONE
package tokenbucket

type Bucket struct {
	cap    int
	tokens int
}

func New(capacity int) *Bucket {
	return &Bucket{cap: capacity, tokens: capacity}
}

func (b *Bucket) Allow() bool {
	return false
}
