"""A DRAM chip is banks of rows of columns, each column as wide as the chip's data pins: capacity = bank groups x
banks x rows x columns x width. A module puts enough chips side by side to fill a 64-bit bus, a rank, and may
add a second rank or a ninth chip per rank for ECC. The memory controller splits each physical address into
column, bank group, bank and row bits. This mapping puts the bank-group bits just above one 64-byte burst,
so consecutive cache lines go to different bank groups and can overlap. The Verilog module addrmap is the
hardware: pure wiring that slices the address."""

chips = (("DDR4 8 Gb x4", 4, 4, 131072, 1024, 4), ("DDR4 8 Gb x8", 4, 4, 65536, 1024, 8),
         ("DDR4 8 Gb x16", 2, 4, 65536, 1024, 16), ("DDR5 16 Gb x8", 8, 4, 65536, 1024, 8),
         ("LPDDR4 8 Gb channel", 1, 8, 65536, 1024, 16))
print("chip                  groups  banks    rows  columns  width  capacity")
for name, groups, banks, rows, cols, width in chips:
    bits = groups * banks * rows * cols * width
    print(f"{name:<20}{groups:8d}{banks:7d}{rows:8d}{cols:9d}{width:7d}{bits >> 30:7d} Gb")
print("DDR4 modules on a 64-bit bus:")
for gb, width, ranks in ((8, 8, 1), (8, 8, 2), (8, 16, 1), (8, 4, 2), (16, 8, 2)):
    per = 64 // width
    ecc = (64 + 8 + width - 1) // width
    words = "one rank" if ranks == 1 else "two ranks"
    print(f"  {words} of {gb} Gb x{width}: {per} chips per rank, {ecc} with ECC, {ranks * per * gb // 8} GB")
print("address        row  bank  group  column  byte")
for a in (0x0, 0x40, 0x80, 0xC0, 0x100, 0x8000, 0x20000, 0x123456789):
    byte = a & 7
    col = (a >> 3 & 7) | (a >> 8 & 127) << 3
    group = a >> 6 & 3
    bank = a >> 15 & 3
    row = a >> 17 & 65535
    print(f"0x{a:09x} {row:6d}{bank:6d}{group:7d}{col:8d}{byte:6d}")
