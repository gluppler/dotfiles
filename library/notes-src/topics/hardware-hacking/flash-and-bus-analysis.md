# Flash Extraction, Logic Analysis & Firmware

External SPI NOR/NAND flash and I2C EEPROMs often store bootloaders, kernels, and root filesystems in plain or compressed images that can be verified offline.

## In-Circuit vs Desoldered Flash Dumping

- **In-circuit SOIC-8 clip**: Clipping onto a soldered SPI NOR flash (`W25Q64`, `MX25L128`) often **back-powers the host SoC** through `VCC`, causing the SoC to drive `CLK`/`MISO`/`MOSI` and corrupt reads.
  - Mitigation 1: Hold the host SoC in reset (`nRST` -> `GND`) while dumping.
  - Mitigation 2: Supply `3.3 V` / `1.8 V` cleanly from a bench supply or desolder with hot air (`~350 °C` + Kapton tape protecting nearby plastics) into a `SOIC-8` ZIF socket.
- **Verify twice**: Always read twice and compare SHA-256 hashes (`sha256sum dump1.bin dump2.bin`). Differing hashes indicate bus contention, poor clip contact, or excessive SPI clock speed (lower `spispeed` in `flashrom`).

```sh
flashrom -p ch341a_spi -r dump1.bin
flashrom -p ch341a_spi -r dump2.bin
sha256sum dump1.bin dump2.bin
```

## Logic Analyzer Protocol Decoding

Sample at least **4x to 10x** the fastest signal frequency (e.g., `>= 24 MHz` for `4 MHz` SPI, `>= 100 MHz` for `20 MHz` QSPI).

```sh
sigrok-cli -d fx2lafw --config samplerate=24M --channels D0=CLK,D1=MOSI,D2=MISO,D3=CS --time 2000 -P spi:clk=CLK:mosi=MOSI:miso=MISO:cs=CS
```

## Firmware Image Carving & Filesystem Extraction

1. Check entropy (`binwalk -E dump.bin`): flat near `1.0` indicates encrypted or compressed payload (`LZMA`/`gzip`/`xz`); structured drops indicate executable code, padding (`0xFF`), or filesystems.
2. Scan magic signatures and extract (`binwalk -e dump.bin`, `unsquashfs`, `jefferson` for JFFS2, `ubi_reader` for UBIFS):

| Signature / Magic | Meaning | Tool |
| --- | --- | --- |
| `hsqs` / `sqsh` | SquashFS (LE/BE) | `unsquashfs` |
| `0x27051956` | U-Boot `uImage` header | `dumpimage -l` |
| `0xD00DFEED` | Flattened Device Tree (`.dtb`) | `dtc -I dtb -O dts` |
| `0x1985` | JFFS2 node | `jefferson` |
| `UBI#` | UBI volume | `ubireader_extract_images` |
