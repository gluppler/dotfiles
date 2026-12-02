"""Small non-volatile memories for a data logger that stores a 16-byte record every 10 seconds for 10 years. An
EEPROM byte survives about a million writes, so rewriting one place wears it out in months; a ring of slots
divides the wear by the number of slots. A microcontroller's flash is erased a page at a time and lasts about
10000 cycles, so it needs more room again. An EEPROM write also takes about 5 ms after the bytes arrive, and the
supply must hold up until it ends: C = I t / dV. FRAM writes at bus speed with no wait and lasts 10^14 writes."""

period, years, record = 10, 10, 16
records = years * 365 * 86400 // period
print(f"{records} records of {record} bytes in {years} years")
cycles = 1000000
print(f"EEPROM, {cycles} writes: one fixed place lasts {cycles * period / 86400:.1f} days")
slots = (records + cycles - 1) // cycles
print(f"  a ring needs {slots} slots ({slots * record} bytes); in a 64 KiB part each of 4096 slots is written "
      f"{records / 4096:.1f} times")
page, erases = 2048, 10000
per = page // record
pages = (records // per + erases - 1) // erases
print(f"microcontroller flash, {page}-byte pages of {per} records, {erases} erases: {records // per} erasures, "
      f"{pages} pages ({pages * page // 1024} KiB)")
print(f"FRAM, 10^14 writes: one fixed place lasts {1e14 * period / (365 * 86400):.0f} years")
bus = (1 + 2 + record) * 9 / 400e3 * 1e6
eeprom = bus + 5000
fram = (1 + 2 + record) * 8 / 20e6 * 1e6
print(f"EEPROM over I2C at 400 kHz: {bus:.1f} us on the bus + 5000 us writing = {eeprom:.1f} us")
print(f"FRAM over SPI at 20 MHz: {fram:.1f} us, finished when the last bit arrives")
current, drop, vdd = 3e-3, 0.8, 3.3
print(f"hold-up to finish a write at {current * 1000:.0f} mA, {vdd:.1f} V falling to {vdd - drop:.1f} V:")
print(f"  EEPROM {current * eeprom / drop:.1f} uF, {current * vdd * eeprom:.1f} uJ per record")
print(f"  FRAM   {current * fram / drop * 1000:.1f} nF, {current * vdd * fram:.3f} uJ per record")
