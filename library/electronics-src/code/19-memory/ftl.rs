// Flash cannot overwrite a page in place: a page is written once, then the whole block of pages around it must be
// erased before it is written again. So a drive's flash translation layer writes each new copy of a logical page to
// the next free page and marks the old copy stale. When free blocks run low it collects garbage: it picks the block
// with the fewest valid pages, copies those pages forward and erases the block. Those copies are extra writes, and
// write amplification = flash pages written / pages the host wrote. This simulation of 64 blocks of 32 pages, under
// uniformly random overwrites, shows how spare space (over-provisioning, OP) brings it down. The estimate
// (1 + OP) / (2 OP) counts all spare pages; this drive also keeps two blocks free for itself, so it does worse.
const BLOCKS: usize = 64;
const PAGES: usize = 32;

struct Drive {
    place: Vec<i64>,
    owner: Vec<i64>,
    valid: [i64; BLOCKS],
    isfree: [bool; BLOCKS],
    queue: [usize; BLOCKS],
    head: usize,
    count: usize,
    active: usize,
    next: usize,
    flash: u64,
}

impl Drive {
    fn program(&mut self, page: usize) {
        if self.next == PAGES {
            self.active = self.queue[self.head];
            self.head = (self.head + 1) % BLOCKS;
            self.count -= 1;
            self.isfree[self.active] = false;
            self.next = 0;
        }
        let new = self.active * PAGES + self.next;
        self.next += 1;
        let old = self.place[page];
        if old >= 0 {
            self.owner[old as usize] = -1;
            self.valid[old as usize / PAGES] -= 1;
        }
        self.place[page] = new as i64;
        self.owner[new] = page as i64;
        self.valid[self.active] += 1;
        self.flash += 1;
    }

    fn collect(&mut self) {
        let mut victim: Option<usize> = None;
        for b in 0..BLOCKS {
            if b != self.active && !self.isfree[b] && victim.map_or(true, |v| self.valid[b] < self.valid[v]) {
                victim = Some(b);
            }
        }
        let victim = victim.unwrap();
        for k in 0..PAGES {
            let page = self.owner[victim * PAGES + k];
            if page >= 0 {
                self.program(page as usize);
            }
        }
        self.queue[(self.head + self.count) % BLOCKS] = victim;
        self.count += 1;
        self.isfree[victim] = true;
    }
}

fn run(logical: usize, writes: usize) -> f64 {
    let mut d = Drive { place: vec![-1; BLOCKS * PAGES], owner: vec![-1; BLOCKS * PAGES], valid: [0; BLOCKS],
                        isfree: [false; BLOCKS], queue: [0; BLOCKS], head: 0, count: BLOCKS - 1, active: 0, next: 0,
                        flash: 0 };
    for i in 0..BLOCKS {
        d.isfree[i] = i > 0;
        d.queue[i] = i + 1;
    }
    for i in 0..logical {
        d.program(i);
    }
    let mut seed: u64 = 12345;
    let (mut host, mut start) = (0u64, 0u64);
    for n in 0..2 * writes {
        if n == writes {
            host = 0;
            start = d.flash;
        }
        while d.count < 2 {
            d.collect();
        }
        seed = (seed * 1103515245 + 12345) % 2147483648;
        d.program((seed % logical as u64) as usize);
        host += 1;
    }
    (d.flash - start) as f64 / host as f64
}

fn main() {
    println!("{} blocks of {} pages = {} pages of flash; random overwrites after a warm-up", BLOCKS, PAGES,
             BLOCKS * PAGES);
    println!("logical pages  spare %  write amplification  estimate (1 + OP) / (2 OP)");
    for logical in [1900, 1800, 1600, 1365, 1024] {
        let op = (BLOCKS * PAGES - logical) as f64 / logical as f64;
        println!("{:13}{:9.1}{:21.2}{:28.2}", logical, op * 100.0, run(logical, 20000), (1.0 + op) / (2.0 * op));
    }
}
