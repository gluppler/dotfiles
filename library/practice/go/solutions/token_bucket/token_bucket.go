package tokenbucket

type Bucket struct {
	cap    int
	tokens int
}

func New(capacity int) *Bucket {
	return &Bucket{cap: capacity, tokens: capacity}
}

func (b *Bucket) Allow() bool {
	if b.tokens <= 0 {
		return false
	}
	b.tokens--
	return true
}

func (b *Bucket) Refill(n int) {
	b.tokens += n
	if b.tokens > b.cap {
		b.tokens = b.cap
	}
}
