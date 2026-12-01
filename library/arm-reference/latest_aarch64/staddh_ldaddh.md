# STADDH, STADDLH — Atomic add on halfword, without return

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/staddh_ldaddh.html)

This instruction atomically loads a 16-bit halfword from memory, adds the value held in a register to it, and stores the result back to memory.

- `STADDH` does not have release semantics.
- `STADDLH` stores to memory with release semantics, as described in *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

This is an alias of [LDADDH, LDADDAH, LDADDALH, LDADDLH](ldaddh.md). This means:

- The encodings in this description are named to match the encodings of [LDADDH, LDADDAH, LDADDALH, LDADDLH](ldaddh.md).
- The description of [LDADDH, LDADDAH, LDADDALH, LDADDLH](ldaddh.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 (size) | 111 | 0 (VR) | 00 | 0 (A) | R | 1 | Rs | 0 (o3) | 000 (opc) | 00 | Rn | 11111 (Rt) |

#### No memory ordering encoding (R == 0)

```asm
STADDH <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDADDH <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### Release encoding (R == 1)

```asm
STADDLH <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDADDLH <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Ws>`**: Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

### Operation

The description of [LDADDH, LDADDAH, LDADDALH, LDADDLH](ldaddh.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [LDADDH, LDADDAH, LDADDALH, LDADDLH](ldaddh.md) gives the operational information for this instruction.
