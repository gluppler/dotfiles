# STCLR, STCLRL — Atomic bit clear on word or doubleword, without return

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stclr_ldclr.html)

This instruction atomically loads a 32-bit word or 64-bit doubleword from memory, performs a bitwise AND with the complement of the value held in a register on it, and stores the result back to memory.

- `STCLR` does not have release semantics.
- `STCLRL` stores to memory with release semantics, as described in *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

This is an alias of [LDCLR, LDCLRA, LDCLRAL, LDCLRL](ldclr.md). This means:

- The encodings in this description are named to match the encodings of [LDCLR, LDCLRA, LDCLRAL, LDCLRL](ldclr.md).
- The description of [LDCLR, LDCLRA, LDCLRAL, LDCLRL](ldclr.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 111 | 0 (VR) | 00 | 0 (A) | R | 1 | Rs | 0 (o3) | 001 (opc) | 00 | Rn | 11111 (Rt) |

#### 32-bit no memory ordering encoding (size == 10 && R == 0)

```asm
STCLR <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDCLR <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 32-bit release encoding (size == 10 && R == 1)

```asm
STCLRL <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDCLRL <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 64-bit no memory ordering encoding (size == 11 && R == 0)

```asm
STCLR <Xs>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDCLR <Xs>, XZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 64-bit release encoding (size == 11 && R == 1)

```asm
STCLRL <Xs>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDCLRL <Xs>, XZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Ws>`**: Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Xs>`**: Is the 64-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.

### Operation

The description of [LDCLR, LDCLRA, LDCLRAL, LDCLRL](ldclr.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [LDCLR, LDCLRA, LDCLRAL, LDCLRL](ldclr.md) gives the operational information for this instruction.
