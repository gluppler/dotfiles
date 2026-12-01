# STCLRH, STCLRLH — Atomic bit clear on halfword, without return

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stclrh_ldclrh.html)

This instruction atomically loads a 16-bit halfword from memory, performs a bitwise AND with the complement of the value held in a register on it, and stores the result back to memory.

- `STCLRH` does not have release semantics.
- `STCLRLH` stores to memory with release semantics, as described in *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

This is an alias of [LDCLRH, LDCLRAH, LDCLRALH, LDCLRLH](ldclrh.md). This means:

- The encodings in this description are named to match the encodings of [LDCLRH, LDCLRAH, LDCLRALH, LDCLRLH](ldclrh.md).
- The description of [LDCLRH, LDCLRAH, LDCLRALH, LDCLRLH](ldclrh.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 (size) | 111 | 0 (VR) | 00 | 0 (A) | R | 1 | Rs | 0 (o3) | 001 (opc) | 00 | Rn | 11111 (Rt) |

#### No memory ordering encoding (R == 0)

```asm
STCLRH <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDCLRH <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### Release encoding (R == 1)

```asm
STCLRLH <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDCLRLH <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Ws>`**: Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

### Operation

The description of [LDCLRH, LDCLRAH, LDCLRALH, LDCLRLH](ldclrh.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [LDCLRH, LDCLRAH, LDCLRALH, LDCLRLH](ldclrh.md) gives the operational information for this instruction.
