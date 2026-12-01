# STUMIN, STUMINL — Atomic unsigned minimum on word or doubleword, without return

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stumin_ldumin.html)

This instruction atomically loads a 32-bit word or 64-bit doubleword from memory, compares it against the value held in a register, and stores the smaller value back to memory, treating the values as unsigned numbers.

- `STUMIN` does not have release semantics.
- `STUMINL` stores to memory with release semantics, as described in *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

This is an alias of [LDUMIN, LDUMINA, LDUMINAL, LDUMINL](ldumin.md). This means:

- The encodings in this description are named to match the encodings of [LDUMIN, LDUMINA, LDUMINAL, LDUMINL](ldumin.md).
- The description of [LDUMIN, LDUMINA, LDUMINAL, LDUMINL](ldumin.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 111 | 0 (VR) | 00 | 0 (A) | R | 1 | Rs | 0 (o3) | 111 (opc) | 00 | Rn | 11111 (Rt) |

#### 32-bit no memory ordering encoding (size == 10 && R == 0)

```asm
STUMIN <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDUMIN <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 32-bit release encoding (size == 10 && R == 1)

```asm
STUMINL <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDUMINL <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 64-bit no memory ordering encoding (size == 11 && R == 0)

```asm
STUMIN <Xs>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDUMIN <Xs>, XZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 64-bit release encoding (size == 11 && R == 1)

```asm
STUMINL <Xs>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDUMINL <Xs>, XZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Ws>`**: Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Xs>`**: Is the 64-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.

### Operation

The description of [LDUMIN, LDUMINA, LDUMINAL, LDUMINL](ldumin.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [LDUMIN, LDUMINA, LDUMINAL, LDUMINL](ldumin.md) gives the operational information for this instruction.
