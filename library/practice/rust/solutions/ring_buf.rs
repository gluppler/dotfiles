struct Ring<const N: usize> {
    buf: [u8; N],
    head: usize,
    tail: usize,
    len: usize,
}

impl<const N: usize> Ring<N> {
    const fn new() -> Self {
        Self { buf: [0; N], head: 0, tail: 0, len: 0 }
    }
    fn push(&mut self, byte: u8) -> bool {
        if self.len == N {
            return false;
        }
        self.buf[self.head] = byte;
        self.head = (self.head + 1) % N;
        self.len += 1;
        true
    }
    fn pop(&mut self) -> Option<u8> {
        if self.len == 0 {
            return None;
        }
        let b = self.buf[self.tail];
        self.tail = (self.tail + 1) % N;
        self.len -= 1;
        Some(b)
    }
}

fn main() {
    let mut r: Ring<2> = Ring::new();
    assert!(r.push(10));
    assert!(r.push(20));
    assert!(!r.push(30));
    assert_eq!(r.pop(), Some(10));
    assert_eq!(r.pop(), Some(20));
    assert_eq!(r.pop(), None);
}
