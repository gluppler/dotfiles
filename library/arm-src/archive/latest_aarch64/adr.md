# ADR — Form PC-relative address

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/adr.html)

This instruction adds an immediate value to the PC value to form a PC-relative address, and writes the result to the destination register.

| 31 | 30..29 | 28..26 | 25..24 | 23..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 0 (op) | immlo | 100 | 00 | immhi | Rd |

#### Encoding

```asm
ADR <Xd>, <label>
```

#### Decode

```asl
let d : integer{} = UInt(Rd);
let imm : bits(64) = SignExtend{}(immhi::immlo);
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<label>`**: Is the program label whose address is to be calculated. Its offset from the address of this instruction, in the range +/-1MB, is encoded in "immhi:immlo".

## Operation

```asl
X{64}(d) = PC64() + imm;
```
