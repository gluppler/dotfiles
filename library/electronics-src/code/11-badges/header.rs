// A Tildagon hexpansion's EEPROM header: 32 bytes, little-endian, the last a checksum of 0x55
// and bytes 1 to 30. Built field by field, checked against the example in the documentation,
// read back, and shown catching a corrupted byte.

const EXAMPLE: [u8; 32] = [
    0x54, 0x48, 0x45, 0x58, 0x32, 0x30, 0x32, 0x34, 0x40, 0x00, 0x40, 0x00, 0x00, 0x00, 0x01, 0x00, 0x55, 0xF0, 0x01, 0x00,
    0x02, 0x00, 0x45, 0x58, 0x41, 0x4D, 0x50, 0x4C, 0x45, 0x00, 0x00, 0xEB,
];

/// `size` bytes, least significant first.
fn little(value: u32, size: usize) -> Vec<u8> {
    (0..size).map(|k| (value >> (8 * k) & 255) as u8).collect()
}

fn checksum(data: &[u8]) -> u8 {
    let mut total = 0x55;
    for byte in &data[1..31] {
        total ^= byte;
    }
    total
}

fn header(vid: u32, pid: u32, name: &str, unique: u32, offset: u32, page: u32, size: u32) -> Vec<u8> {
    let mut data = b"THEX2024".to_vec(); // the magic
    for (value, width) in [(offset, 2), (page, 2), (size, 4), (vid, 2), (pid, 2), (unique, 2)] {
        data.extend(little(value, width));
    }
    let name = name.as_bytes();
    for k in 0..9 {
        data.push(if k < name.len() { name[k] } else { 0 }); // the name, padded with zero bytes
    }
    let sum = checksum(&data);
    data.push(sum);
    data
}

fn field(data: &[u8], at: usize, size: usize) -> u32 {
    let mut value = 0;
    for k in 0..size {
        value |= (data[at + k] as u32) << (8 * k);
    }
    value
}

fn main() {
    let mut data = header(0xF055, 0x0001, "EXAMPLE", 2, 64, 64, 0x10000);
    for row in [0, 16] {
        let line: Vec<String> = data[row..row + 16].iter().map(|b| format!("{:02x}", b)).collect();
        println!("{}", line.join(" "));
    }
    let same = data == EXAMPLE;
    println!("{}", if same { "the same 32 bytes as the example in the documentation" } else { "different from the documentation" });
    let mut name = String::new();
    for &b in &data[22..31] {
        if b == 0 {
            break;
        }
        name.push(b as char);
    }
    println!(
        "magic {}: pages of {} bytes from offset {}, {} bytes in all",
        String::from_utf8_lossy(&data[..8]),
        field(&data, 10, 2),
        field(&data, 8, 2),
        field(&data, 12, 4)
    );
    println!(
        "vendor 0x{:04x}, product 0x{:04x}, unique {}, name {}, checksum 0x{:02x}: {}",
        field(&data, 16, 2),
        field(&data, 18, 2),
        field(&data, 20, 2),
        name,
        data[31],
        if checksum(&data) == data[31] { "good" } else { "corrupt" }
    );
    data[20] ^= 1; // one bit flipped in the unique ID
    println!(
        "with one bit of byte 20 flipped the checksum works out to 0x{:02x} against 0x{:02x}: {}",
        checksum(&data),
        data[31],
        if checksum(&data) == data[31] { "good" } else { "corrupt" }
    );
}
