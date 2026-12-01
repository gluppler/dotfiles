# STSMINH, STSMINLH — Atomic signed minimum on halfword, without return

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stsminh_ldsminh.html)

This instruction atomically loads a 16-bit halfword from memory, compares it against the value held in a register, and stores the smaller value back to memory, treating the values as signed numbers.

- `STSMINH` does not have release semantics.
- `STSMINLH` stores to memory with release semantics, as described in *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

This is an alias of [LDSMINH, LDSMINAH, LDSMINALH, LDSMINLH](ldsminh.md). This means:

- The encodings in this description are named to match the encodings of [LDSMINH, LDSMINAH, LDSMINALH, LDSMINLH](ldsminh.md).
- The description of [LDSMINH, LDSMINAH, LDSMINALH, LDSMINLH](ldsminh.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 (size) | 111 | 0 (VR) | 00 | 0 (A) | R | 1 | Rs | 0 (o3) | 101 (opc) | 00 | Rn | 11111 (Rt) |

#### No memory ordering encoding (R == 0)

```asm
STSMINH <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSMINH <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### Release encoding (R == 1)

```asm
STSMINLH <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSMINLH <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Ws>`**: Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

### Operation

The description of [LDSMINH, LDSMINAH, LDSMINALH, LDSMINLH](ldsminh.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [LDSMINH, LDSMINAH, LDSMINALH, LDSMINLH](ldsminh.md) gives the operational information for this instruction.
