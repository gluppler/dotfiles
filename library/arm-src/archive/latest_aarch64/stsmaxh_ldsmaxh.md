# STSMAXH, STSMAXLH — Atomic signed maximum on halfword, without return

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stsmaxh_ldsmaxh.html)

This instruction atomically loads a 16-bit halfword from memory, compares it against the value held in a register, and stores the larger value back to memory, treating the values as signed numbers.

- `STSMAXH` does not have release semantics.
- `STSMAXLH` stores to memory with release semantics, as described in *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

This is an alias of [LDSMAXH, LDSMAXAH, LDSMAXALH, LDSMAXLH](ldsmaxh.md). This means:

- The encodings in this description are named to match the encodings of [LDSMAXH, LDSMAXAH, LDSMAXALH, LDSMAXLH](ldsmaxh.md).
- The description of [LDSMAXH, LDSMAXAH, LDSMAXALH, LDSMAXLH](ldsmaxh.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 (size) | 111 | 0 (VR) | 00 | 0 (A) | R | 1 | Rs | 0 (o3) | 100 (opc) | 00 | Rn | 11111 (Rt) |

#### No memory ordering encoding (R == 0)

```asm
STSMAXH <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSMAXH <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### Release encoding (R == 1)

```asm
STSMAXLH <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSMAXLH <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Ws>`**: Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

### Operation

The description of [LDSMAXH, LDSMAXAH, LDSMAXALH, LDSMAXLH](ldsmaxh.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [LDSMAXH, LDSMAXAH, LDSMAXALH, LDSMAXLH](ldsmaxh.md) gives the operational information for this instruction.
