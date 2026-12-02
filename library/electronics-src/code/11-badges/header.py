"""A Tildagon hexpansion's EEPROM header: 32 bytes, little-endian, the last a checksum of 0x55
and bytes 1 to 30. Built field by field, checked against the example in the documentation,
read back, and shown catching a corrupted byte."""

EXAMPLE = (0x54, 0x48, 0x45, 0x58, 0x32, 0x30, 0x32, 0x34, 0x40, 0x00, 0x40, 0x00, 0x00, 0x00, 0x01, 0x00,
           0x55, 0xF0, 0x01, 0x00, 0x02, 0x00, 0x45, 0x58, 0x41, 0x4D, 0x50, 0x4C, 0x45, 0x00, 0x00, 0xEB)


def little(value, size):
    """`size` bytes, least significant first."""
    out = []
    for k in range(size):
        out.append(value >> (8 * k) & 255)
    return out


def checksum(data):
    total = 0x55
    for k in range(1, 31):
        total ^= data[k]
    return total


def header(vid, pid, name, unique, offset, page, size):
    data = [ord(c) for c in "THEX2024"]  # the magic
    data += little(offset, 2) + little(page, 2) + little(size, 4) + little(vid, 2) + little(pid, 2) + little(unique, 2)
    for k in range(9):  # the name, padded with zero bytes
        data.append(ord(name[k]) if k < len(name) else 0)
    return data + [checksum(data)]


def field(data, at, size):
    value = 0
    for k in range(size):
        value |= data[at + k] << (8 * k)
    return value


data = header(0xF055, 0x0001, "EXAMPLE", 2, 64, 64, 0x10000)
for row in (0, 16):
    print(" ".join(f"{b:02x}" for b in data[row:row + 16]))
same = True
for k in range(32):
    same = same and data[k] == EXAMPLE[k]
print("the same 32 bytes as the example in the documentation" if same else "different from the documentation")
name = ""
for k in range(22, 31):
    if data[k] == 0:
        break
    name += chr(data[k])
print(f"magic {''.join(chr(b) for b in data[:8])}: pages of {field(data, 10, 2)} bytes from offset {field(data, 8, 2)}, "
      f"{field(data, 12, 4)} bytes in all")
print(f"vendor 0x{field(data, 16, 2):04x}, product 0x{field(data, 18, 2):04x}, unique {field(data, 20, 2)}, "
      f"name {name}, checksum 0x{data[31]:02x}: {'good' if checksum(data) == data[31] else 'corrupt'}")
data[20] ^= 1  # one bit flipped in the unique ID
print(f"with one bit of byte 20 flipped the checksum works out to 0x{checksum(data):02x} against 0x{data[31]:02x}: "
      f"{'good' if checksum(data) == data[31] else 'corrupt'}")
