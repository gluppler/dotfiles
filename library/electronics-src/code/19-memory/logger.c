/* Small non-volatile memories for a data logger that stores a 16-byte record every 10 seconds for 10 years. An
   EEPROM byte survives about a million writes, so rewriting one place wears it out in months; a ring of slots
   divides the wear by the number of slots. A microcontroller's flash is erased a page at a time and lasts about
   10000 cycles, so it needs more room again. An EEPROM write also takes about 5 ms after the bytes arrive, and the
   supply must hold up until it ends: C = I t / dV. FRAM writes at bus speed with no wait and lasts 10^14 writes. */
#include <stdio.h>

int main(void)
{
    long period = 10, years = 10, record = 16, records, cycles = 1000000, slots, page = 2048, erases = 10000, per,
         pages;
    double bus, eeprom, fram, current = 3e-3, drop = 0.8, vdd = 3.3;
    records = years * 365 * 86400 / period;
    printf("%ld records of %ld bytes in %ld years\n", records, record, years);
    printf("EEPROM, %ld writes: one fixed place lasts %.1f days\n", cycles, (double)(cycles * period) / 86400);
    slots = (records + cycles - 1) / cycles;
    printf("  a ring needs %ld slots (%ld bytes); in a 64 KiB part each of 4096 slots is written %.1f times\n", slots,
           slots * record, records / 4096.0);
    per = page / record;
    pages = (records / per + erases - 1) / erases;
    printf("microcontroller flash, %ld-byte pages of %ld records, %ld erases: %ld erasures, %ld pages (%ld KiB)\n", page,
           per, erases, records / per, pages, pages * page / 1024);
    printf("FRAM, 10^14 writes: one fixed place lasts %.0f years\n", 1e14 * period / (365 * 86400));
    bus = (double)((1 + 2 + record) * 9) / 400e3 * 1e6;
    eeprom = bus + 5000;
    fram = (double)((1 + 2 + record) * 8) / 20e6 * 1e6;
    printf("EEPROM over I2C at 400 kHz: %.1f us on the bus + 5000 us writing = %.1f us\n", bus, eeprom);
    printf("FRAM over SPI at 20 MHz: %.1f us, finished when the last bit arrives\n", fram);
    printf("hold-up to finish a write at %.0f mA, %.1f V falling to %.1f V:\n", current * 1000, vdd, vdd - drop);
    printf("  EEPROM %.1f uF, %.1f uJ per record\n", current * eeprom / drop, current * vdd * eeprom);
    printf("  FRAM   %.1f nF, %.3f uJ per record\n", current * fram / drop * 1000, current * vdd * fram);
    return 0;
}
