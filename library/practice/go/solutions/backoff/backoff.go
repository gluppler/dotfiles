package backoff

func DelayMs(baseMs, maxMs, attempt int) int {
	if attempt < 0 {
		attempt = 0
	}
	d := baseMs << attempt
	if d > maxMs || d < baseMs {
		return maxMs
	}
	return d
}
