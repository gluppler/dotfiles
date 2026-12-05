package workerpool

import "sync"

func SumSquares(nums []int, workers int) int {
	if workers < 1 {
		workers = 1
	}
	jobs := make(chan int, len(nums))
	out := make(chan int, len(nums))
	var wg sync.WaitGroup
	for i := 0; i < workers; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for n := range jobs {
				out <- n * n
			}
		}()
	}
	for _, n := range nums {
		jobs <- n
	}
	close(jobs)
	wg.Wait()
	close(out)
	sum := 0
	for v := range out {
		sum += v
	}
	return sum
}
