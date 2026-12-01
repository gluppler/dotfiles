# MOV (inverted wide immediate) — Move inverted wide immediate value

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_movn.html)

This instruction moves an inverted 16-bit immediate value to a register.

This is an alias of [MOVN](movn.md). This means:

- The encodings in this description are named to match the encodings of [MOVN](movn.md).
- The description of [MOVN](movn.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..23 | 22..21 | 20..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| sf | 00 (opc) | 100101 | hw | imm16 | Rd |

#### 32-bit encoding (sf == 0 && hw == 0x)

```asm
MOV <Wd>, #<imm>
```

*is equivalent to*

```asm
MOVN <Wd>, #<imm16>, LSL #<shift>
```

*and is the preferred disassembly when `!(IsZero(imm16) && hw != '00') && !IsOnes(imm16)`.*

#### 64-bit encoding (sf == 1)

```asm
MOV <Xd>, #<imm>
```

*is equivalent to*

```asm
MOVN <Xd>, #<imm16>, LSL #<shift>
```

*and is the preferred disassembly when `!(IsZero(imm16) && hw != '00')`.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<imm>`**: For the "32-bit" variant: is a 32-bit immediate, the bitwise inverse of which can be encoded in "imm16:hw", but excluding 0xFFFF0000 and 0x0000FFFF.
- **`<imm>`**: For the "64-bit" variant: is a 64-bit immediate, the bitwise inverse of which can be encoded in "imm16:hw".
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.

### Operation

The description of [MOVN](movn.md) gives the operational pseudocode for this instruction.
