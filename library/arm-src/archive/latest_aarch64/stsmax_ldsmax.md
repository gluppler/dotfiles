# STSMAX, STSMAXL — Atomic signed maximum on word or doubleword, without return

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stsmax_ldsmax.html)

This instruction atomically loads a 32-bit word or 64-bit doubleword from memory, compares it against the value held in a register, and stores the larger value back to memory, treating the values as signed numbers.

- `STSMAX` does not have release semantics.
- `STSMAXL` stores to memory with release semantics, as described in *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

This is an alias of [LDSMAX, LDSMAXA, LDSMAXAL, LDSMAXL](ldsmax.md). This means:

- The encodings in this description are named to match the encodings of [LDSMAX, LDSMAXA, LDSMAXAL, LDSMAXL](ldsmax.md).
- The description of [LDSMAX, LDSMAXA, LDSMAXAL, LDSMAXL](ldsmax.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 111 | 0 (VR) | 00 | 0 (A) | R | 1 | Rs | 0 (o3) | 100 (opc) | 00 | Rn | 11111 (Rt) |

#### 32-bit no memory ordering encoding (size == 10 && R == 0)

```asm
STSMAX <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSMAX <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 32-bit release encoding (size == 10 && R == 1)

```asm
STSMAXL <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSMAXL <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 64-bit no memory ordering encoding (size == 11 && R == 0)

```asm
STSMAX <Xs>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSMAX <Xs>, XZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 64-bit release encoding (size == 11 && R == 1)

```asm
STSMAXL <Xs>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSMAXL <Xs>, XZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Ws>`**: Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Xs>`**: Is the 64-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.

### Operation

The description of [LDSMAX, LDSMAXA, LDSMAXAL, LDSMAXL](ldsmax.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [LDSMAX, LDSMAXA, LDSMAXAL, LDSMAXL](ldsmax.md) gives the operational information for this instruction.
