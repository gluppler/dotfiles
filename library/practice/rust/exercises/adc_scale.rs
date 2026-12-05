fn adc_to_mv(raw: u16, vref_mv: u32) -> u32 {
    let _ = (raw, vref_mv);
    todo!()
}

fn main() {
    assert_eq!(adc_to_mv(0, 3300), 0);
    assert_eq!(adc_to_mv(4095, 3300), 3300);
}
