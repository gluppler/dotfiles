// A DRAM chip is banks of rows of columns, each column as wide as the chip's data pins: capacity = bank groups x
// banks x rows x columns x width. A module puts enough chips side by side to fill a 64-bit bus, a rank, and may
// add a second rank or a ninth chip per rank for ECC. The memory controller splits each physical address into
// column, bank group, bank and row bits. This mapping puts the bank-group bits just above one 64-byte burst,
// so consecutive cache lines go to different bank groups and can overlap. The Verilog module addrmap is the
// hardware: pure wiring that slices the address.
fn main() {
    let names = ["DDR4 8 Gb x4", "DDR4 8 Gb x8", "DDR4 8 Gb x16", "DDR5 16 Gb x8", "LPDDR4 8 Gb channel"];
    let spec: [[u64; 5]; 5] = [[4, 4, 131072, 1024, 4], [4, 4, 65536, 1024, 8], [2, 4, 65536, 1024, 16],
                               [8, 4, 65536, 1024, 8], [1, 8, 65536, 1024, 16]];
    println!("chip                  groups  banks    rows  columns  width  capacity");
    for (i, s) in spec.iter().enumerate() {
        let bits = s[0] * s[1] * s[2] * s[3] * s[4];
        println!("{:<20}{:8}{:7}{:8}{:9}{:7}{:7} Gb", names[i], s[0], s[1], s[2], s[3], s[4], bits >> 30);
    }
    println!("DDR4 modules on a 64-bit bus:");
    for m in [[8, 8, 1], [8, 8, 2], [8, 16, 1], [8, 4, 2], [16, 8, 2]] {
        let (gb, width, ranks): (u32, u32, u32) = (m[0], m[1], m[2]);
        let per = 64 / width;
        let ecc = (64 + 8 + width - 1) / width;
        let words = if ranks == 1 { "one rank" } else { "two ranks" };
        println!("  {} of {} Gb x{}: {} chips per rank, {} with ECC, {} GB", words, gb, width, per, ecc,
                 ranks * per * gb / 8);
    }
    println!("address        row  bank  group  column  byte");
    for a in [0x0u64, 0x40, 0x80, 0xC0, 0x100, 0x8000, 0x20000, 0x123456789] {
        let (byte, col) = (a & 7, (a >> 3 & 7) | (a >> 8 & 127) << 3);
        let (group, bank, row) = (a >> 6 & 3, a >> 15 & 3, a >> 17 & 65535);
        println!("0x{:09x} {:6}{:6}{:7}{:8}{:6}", a, row, bank, group, col, byte);
    }
}
