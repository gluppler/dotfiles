// Small non-volatile memories for a data logger that stores a 16-byte record every 10 seconds for 10 years. An
// EEPROM byte survives about a million writes, so rewriting one place wears it out in months; a ring of slots
// divides the wear by the number of slots. A microcontroller's flash is erased a page at a time and lasts about
// 10000 cycles, so it needs more room again. An EEPROM write also takes about 5 ms after the bytes arrive, and the
// supply must hold up until it ends: C = I t / dV. FRAM writes at bus speed with no wait and lasts 10^14 writes.
fn main() {
    let (period, years, record): (i64, i64, i64) = (10, 10, 16);
    let records = years * 365 * 86400 / period;
    println!("{} records of {} bytes in {} years", records, record, years);
    let cycles: i64 = 1000000;
    println!("EEPROM, {} writes: one fixed place lasts {:.1} days", cycles, (cycles * period) as f64 / 86400.0);
    let slots = (records + cycles - 1) / cycles;
    println!("  a ring needs {} slots ({} bytes); in a 64 KiB part each of 4096 slots is written {:.1} times", slots,
             slots * record, records as f64 / 4096.0);
    let (page, erases): (i64, i64) = (2048, 10000);
    let per = page / record;
    let pages = (records / per + erases - 1) / erases;
    println!("microcontroller flash, {}-byte pages of {} records, {} erases: {} erasures, {} pages ({} KiB)", page, per,
             erases, records / per, pages, pages * page / 1024);
    println!("FRAM, 10^14 writes: one fixed place lasts {:.0} years", 1e14 * period as f64 / (365.0 * 86400.0));
    let bus = ((1 + 2 + record) * 9) as f64 / 400e3 * 1e6;
    let eeprom = bus + 5000.0;
    let fram = ((1 + 2 + record) * 8) as f64 / 20e6 * 1e6;
    println!("EEPROM over I2C at 400 kHz: {:.1} us on the bus + 5000 us writing = {:.1} us", bus, eeprom);
    println!("FRAM over SPI at 20 MHz: {:.1} us, finished when the last bit arrives", fram);
    let (current, drop, vdd): (f64, f64, f64) = (3e-3, 0.8, 3.3);
    println!("hold-up to finish a write at {:.0} mA, {:.1} V falling to {:.1} V:", current * 1000.0, vdd, vdd - drop);
    println!("  EEPROM {:.1} uF, {:.1} uJ per record", current * eeprom / drop, current * vdd * eeprom);
    println!("  FRAM   {:.1} nF, {:.3} uJ per record", current * fram / drop * 1000.0, current * vdd * fram);
}
