// Flash cannot overwrite a page in place: a page is written once, then the whole block of pages around it must be
// erased before it is written again. So a drive's flash translation layer writes each new copy of a logical page to
// the next free page and marks the old copy stale. When free blocks run low it collects garbage: it picks the block
// with the fewest valid pages, copies those pages forward and erases the block. Those copies are extra writes, and
// write amplification = flash pages written / pages the host wrote. This simulation of 64 blocks of 32 pages, under
// uniformly random overwrites, shows how spare space (over-provisioning, OP) brings it down. The estimate
// (1 + OP) / (2 OP) counts all spare pages; this drive also keeps two blocks free for itself, so it does worse.
package main

import "fmt"

const blocks, pages = 64, 32

type drive struct {
	where, owner              []int
	valid                     [blocks]int
	isfree                    [blocks]bool
	queue                     [blocks]int
	head, count, active, next int
	flash                     int
}

func (d *drive) program(page int) {
	if d.next == pages {
		d.active = d.queue[d.head]
		d.head = (d.head + 1) % blocks
		d.count--
		d.isfree[d.active] = false
		d.next = 0
	}
	n := d.active*pages + d.next
	d.next++
	if old := d.where[page]; old >= 0 {
		d.owner[old] = -1
		d.valid[old/pages]--
	}
	d.where[page] = n
	d.owner[n] = page
	d.valid[d.active]++
	d.flash++
}

func (d *drive) collect() {
	victim := -1
	for b := 0; b < blocks; b++ {
		if b != d.active && !d.isfree[b] && (victim < 0 || d.valid[b] < d.valid[victim]) {
			victim = b
		}
	}
	for k := 0; k < pages; k++ {
		if page := d.owner[victim*pages+k]; page >= 0 {
			d.program(page)
		}
	}
	d.queue[(d.head+d.count)%blocks] = victim
	d.count++
	d.isfree[victim] = true
}

func run(logical, writes int) float64 {
	d := &drive{where: make([]int, blocks*pages), owner: make([]int, blocks*pages), count: blocks - 1}
	for i := range d.where {
		d.where[i], d.owner[i] = -1, -1
	}
	for i := 0; i < blocks; i++ {
		d.isfree[i] = i > 0
		d.queue[i] = i + 1
	}
	for i := 0; i < logical; i++ {
		d.program(i)
	}
	seed := uint64(12345)
	host, start := 0, 0
	for n := 0; n < 2*writes; n++ {
		if n == writes {
			host, start = 0, d.flash
		}
		for d.count < 2 {
			d.collect()
		}
		seed = (seed*1103515245 + 12345) % 2147483648
		d.program(int(seed % uint64(logical)))
		host++
	}
	return float64(d.flash-start) / float64(host)
}

func main() {
	fmt.Printf("%d blocks of %d pages = %d pages of flash; random overwrites after a warm-up\n", blocks, pages,
		blocks*pages)
	fmt.Println("logical pages  spare %  write amplification  estimate (1 + OP) / (2 OP)")
	for _, logical := range []int{1900, 1800, 1600, 1365, 1024} {
		op := float64(blocks*pages-logical) / float64(logical)
		fmt.Printf("%13d%9.1f%21.2f%28.2f\n", logical, op*100, run(logical, 20000), (1+op)/(2*op))
	}
}
