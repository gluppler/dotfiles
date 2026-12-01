# STSET, STSETL — Atomic bit set on word or doubleword, without return

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stset_ldset.html)

This instruction atomically loads a 32-bit word or 64-bit doubleword from memory, performs a bitwise OR with the value held in a register on it, and stores the result back to memory.

- `STSET` does not have release semantics.
- `STSETL` stores to memory with release semantics, as described in *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

This is an alias of [LDSET, LDSETA, LDSETAL, LDSETL](ldset.md). This means:

- The encodings in this description are named to match the encodings of [LDSET, LDSETA, LDSETAL, LDSETL](ldset.md).
- The description of [LDSET, LDSETA, LDSETAL, LDSETL](ldset.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 111 | 0 (VR) | 00 | 0 (A) | R | 1 | Rs | 0 (o3) | 011 (opc) | 00 | Rn | 11111 (Rt) |

#### 32-bit no memory ordering encoding (size == 10 && R == 0)

```asm
STSET <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSET <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 32-bit release encoding (size == 10 && R == 1)

```asm
STSETL <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSETL <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 64-bit no memory ordering encoding (size == 11 && R == 0)

```asm
STSET <Xs>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSET <Xs>, XZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 64-bit release encoding (size == 11 && R == 1)

```asm
STSETL <Xs>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDSETL <Xs>, XZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Ws>`**: Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Xs>`**: Is the 64-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.

### Operation

The description of [LDSET, LDSETA, LDSETAL, LDSETL](ldset.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [LDSET, LDSETA, LDSETAL, LDSETL](ldset.md) gives the operational information for this instruction.
