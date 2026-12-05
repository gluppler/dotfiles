fn crc8(data: &[u8]) -> u8 {
    let _ = data;
    todo!()
}

fn main() {
    assert_eq!(crc8(b"123456789"), 0xF4);
}
