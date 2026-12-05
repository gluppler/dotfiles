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
        let _ = byte;
        todo!()
    }
    fn pop(&mut self) -> Option<u8> {
        todo!()
    }
}

fn main() {
    let mut r: Ring<2> = Ring::new();
    assert!(r.push(10));
    assert!(r.push(20));
    assert!(!r.push(30));
    assert_eq!(r.pop(), Some(10));
}
