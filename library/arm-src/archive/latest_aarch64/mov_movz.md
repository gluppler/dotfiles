# MOV (wide immediate) — Move wide immediate value

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_movz.html)

This instruction moves a 16-bit immediate value to a register.

This is an alias of [MOVZ](movz.md). This means:

- The encodings in this description are named to match the encodings of [MOVZ](movz.md).
- The description of [MOVZ](movz.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..23 | 22..21 | 20..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| sf | 10 (opc) | 100101 | hw | imm16 | Rd |

#### 32-bit encoding (sf == 0 && hw == 0x)

```asm
MOV <Wd>, #<imm>
```

*is equivalent to*

```asm
MOVZ <Wd>, #<imm16>, LSL #<shift>
```

*and is the preferred disassembly when `!(IsZero(imm16) && hw != '00')`.*

#### 64-bit encoding (sf == 1)

```asm
MOV <Xd>, #<imm>
```

*is equivalent to*

```asm
MOVZ <Xd>, #<imm16>, LSL #<shift>
```

*and is the preferred disassembly when `!(IsZero(imm16) && hw != '00')`.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<imm>`**: For the "32-bit" variant: is a 32-bit immediate which can be encoded in "imm16:hw".
- **`<imm>`**: For the "64-bit" variant: is a 64-bit immediate which can be encoded in "imm16:hw".
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.

### Operation

The description of [MOVZ](movz.md) gives the operational pseudocode for this instruction.
