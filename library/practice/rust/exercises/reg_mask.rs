fn write_field(reg: u32, shift: u32, width: u32, val: u32) -> u32 {
    let _ = (reg, shift, width, val);
    todo!()
}

fn main() {
    assert_eq!(write_field(0xFFFF_0000, 4, 3, 0b101), 0xFFFF_0050);
}
