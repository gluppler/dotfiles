// Small non-volatile memories for a data logger that stores a 16-byte record every 10 seconds for 10 years. An
// EEPROM byte survives about a million writes, so rewriting one place wears it out in months; a ring of slots
// divides the wear by the number of slots. A microcontroller's flash is erased a page at a time and lasts about
// 10000 cycles, so it needs more room again. An EEPROM write also takes about 5 ms after the bytes arrive, and the
// supply must hold up until it ends: C = I t / dV. FRAM writes at bus speed with no wait and lasts 10^14 writes.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module logger;
    longint period, years, record, records, cycles, slots, page, erases, per, pages;
    real bus, eeprom, fram, current, drop, vdd;

    initial begin
        period = 10; years = 10; record = 16;
        records = years * 365 * 86400 / period;
        $display("%0d records of %0d bytes in %0d years", records, record, years);
        cycles = 1000000;
        $display("EEPROM, %0d writes: one fixed place lasts %.1f days", cycles, 1.0 * cycles * period / 86400);
        slots = (records + cycles - 1) / cycles;
        $display("  a ring needs %0d slots (%0d bytes); in a 64 KiB part each of 4096 slots is written %.1f times", slots,
                 slots * record, records / 4096.0);
        page = 2048; erases = 10000;
        per = page / record;
        pages = (records / per + erases - 1) / erases;
        $display("microcontroller flash, %0d-byte pages of %0d records, %0d erases: %0d erasures, %0d pages (%0d KiB)",
                 page, per, erases, records / per, pages, pages * page / 1024);
        $display("FRAM, 10^14 writes: one fixed place lasts %.0f years", 1e14 * period / (365.0 * 86400));
        bus = 1.0 * ((1 + 2 + record) * 9) / 400e3 * 1e6;
        eeprom = bus + 5000;
        fram = 1.0 * ((1 + 2 + record) * 8) / 20e6 * 1e6;
        $display("EEPROM over I2C at 400 kHz: %.1f us on the bus + 5000 us writing = %.1f us", bus, eeprom);
        $display("FRAM over SPI at 20 MHz: %.1f us, finished when the last bit arrives", fram);
        current = 3e-3; drop = 0.8; vdd = 3.3;
        $display("hold-up to finish a write at %.0f mA, %.1f V falling to %.1f V:", current * 1000, vdd, vdd - drop);
        $display("  EEPROM %.1f uF, %.1f uJ per record", current * eeprom / drop, current * vdd * eeprom);
        $display("  FRAM   %.1f nF, %.3f uJ per record", current * fram / drop * 1000, current * vdd * fram);
        $finish(0);
    end
endmodule
