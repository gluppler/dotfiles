# ADRP — Form PC-relative address to 4KB page

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/adrp.html)

This instruction adds an immediate value that is shifted left by 12 bits, to the PC value to form a PC-relative address, with the bottom 12 bits masked out, and writes the result to the destination register.

| 31 | 30..29 | 28..26 | 25..24 | 23..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 1 (op) | immlo | 100 | 00 | immhi | Rd |

#### Encoding

```asm
ADRP <Xd>, <label>
```

#### Decode

```asl
let d : integer{} = UInt(Rd);
let imm : bits(64) = SignExtend{}(immhi::immlo::Zeros{12});
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<label>`**: Is the program label whose 4KB page address is to be calculated. Its offset from the page address of this instruction, in the range +/-4GB, is encoded as "immhi:immlo" times 4096.

## Operation

```asl
let base : bits(64) = PC64()[63:12]::Zeros{12};
X{64}(d) = base + imm;
```
