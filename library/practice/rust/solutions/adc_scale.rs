fn adc_to_mv(raw: u16, vref_mv: u32) -> u32 {
    ((raw as u32) * vref_mv) / 4095
}

fn main() {
    assert_eq!(adc_to_mv(0, 3300), 0);
    assert_eq!(adc_to_mv(4095, 3300), 3300);
    assert_eq!(adc_to_mv(2047, 3300), 1649);
}
