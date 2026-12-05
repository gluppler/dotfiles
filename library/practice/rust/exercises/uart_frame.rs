fn valid_frame(frame: &[u8]) -> bool {
    let _ = frame;
    todo!()
}

fn main() {
    assert!(valid_frame(&[0xAA, 0x10, 0x20, 0x30, 0x55]));
    assert!(!valid_frame(&[0xAA, 0x10, 0x20, 0x00, 0x55]));
}
