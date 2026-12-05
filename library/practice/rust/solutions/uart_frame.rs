fn valid_frame(frame: &[u8]) -> bool {
    if frame.len() < 4 || frame[0] != 0xAA || frame[frame.len() - 1] != 0x55 {
        return false;
    }
    let mut xor = 0u8;
    for &b in &frame[1..frame.len() - 2] {
        xor ^= b;
    }
    xor == frame[frame.len() - 2]
}

fn main() {
    assert!(valid_frame(&[0xAA, 0x10, 0x20, 0x30, 0x55]));
    assert!(!valid_frame(&[0xAA, 0x10, 0x20, 0x00, 0x55]));
}
