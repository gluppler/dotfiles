// Four caches of 1 KiB with 16-byte lines and least-recently-used replacement, against four ways of walking
// memory. A line's address splits into a tag, a set index and an offset; with W ways a cache has 64 / W sets, and
// a line may sit in any way of its own set. Arrays exactly 1 KiB apart land in the same sets: a direct-mapped
// cache throws each line out to load the other array's, and three arrays defeat two ways. Walking a 32 x 32
// matrix of 4-byte numbers down its columns strides 128 bytes, which crowds a few sets; only full associativity
// keeps the lines long enough to reuse. Average access time = hit time + miss rate x miss penalty, level by level.
package main

import "fmt"

func run(ways int, trace []int) int {
	sets := 64 / ways
	tags := make([]int, 64)
	used := make([]int, 64)
	for w := range tags {
		tags[w] = -1
	}
	hits := 0
	for t, addr := range trace {
		line := addr / 16
		s, tag := line%sets, line/sets
		base := s * ways
		way := -1
		for w := base; w < base+ways; w++ {
			if tags[w] == tag {
				way = w
			}
		}
		if way >= 0 {
			hits++
		} else {
			way = base
			for w := base; w < base+ways; w++ {
				if used[w] < used[way] {
					way = w
				}
			}
			tags[way] = tag
		}
		used[way] = t + 1
	}
	return hits
}

func main() {
	var two, three, rows, cols []int
	for i := 0; i < 256; i++ {
		two = append(two, 4*i, 1024+4*i)
		three = append(three, 4*i, 1024+4*i, 2048+4*i)
	}
	for r := 0; r < 32; r++ {
		for c := 0; c < 32; c++ {
			rows = append(rows, 4*(32*r+c))
			cols = append(cols, 4*(32*c+r))
		}
	}
	names := []string{"a[i] + b[i], arrays 1 KiB apart", "a[i] + b[i] + c[i], 1 KiB apart",
		"32 x 32 matrix, along its rows", "32 x 32 matrix, down its columns"}
	fmt.Println("hit rate, %                        direct  2-way  4-way  fully")
	for n, trace := range [][]int{two, three, rows, cols} {
		fmt.Printf("%-34s", names[n])
		for _, ways := range []int{1, 2, 4, 64} {
			fmt.Printf("%7.1f", 100*float64(run(ways, trace))/float64(len(trace)))
		}
		fmt.Println()
	}
	l1, m1, l2, m2, dram := 1.0, 0.05, 4.0, 0.20, 80.0
	fmt.Printf("L1 %.0f ns, %.0f %% misses; L2 %.0f ns, %.0f %% of those miss; DRAM %.0f ns\n", l1, m1*100, l2, m2*100,
		dram)
	fmt.Printf("  average access, L1 and DRAM:        %.2f ns\n", l1+m1*dram)
	fmt.Printf("  average access, L1, L2 and DRAM:    %.2f ns\n", l1+m1*(l2+m2*dram))
}
