fn write_field(reg: u32, shift: u32, width: u32, val: u32) -> u32 {
    let mask = ((1u32 << width) - 1) << shift;
    (reg & !mask) | ((val << shift) & mask)
}

fn main() {
    assert_eq!(write_field(0xFFFF_0000, 4, 3, 0b101), 0xFFFF_0050);
}
