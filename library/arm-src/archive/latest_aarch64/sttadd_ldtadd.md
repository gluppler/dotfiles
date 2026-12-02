# STTADD, STTADDL — Atomic add unprivileged, without return

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sttadd_ldtadd.html)

This instruction atomically loads a 32-bit word or 64-bit doubleword from memory, adds the value held in a register to it, and stores the result back to memory.

- `STTADD` does not have release semantics.
- `STTADDL` stores to memory with release semantics, as described in *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

This is an alias of [LDTADD, LDTADDA, LDTADDAL, LDTADDL](ldtadd.md). This means:

- The encodings in this description are named to match the encodings of [LDTADD, LDTADDA, LDTADDAL, LDTADDL](ldtadd.md).
- The description of [LDTADD, LDTADDA, LDTADDAL, LDTADDL](ldtadd.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Integer class (FEAT_LSUI)

| 31 | 30 | 29..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | sz | 011001 | 0 (A) | R | 1 | Rs | 0 (o3) | 000 (opc) | 01 | Rn | 11111 (Rt) |

#### 32-bit no memory ordering encoding (sz == 0 && R == 0)

```asm
STTADD <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDTADD <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 32-bit release encoding (sz == 0 && R == 1)

```asm
STTADDL <Ws>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDTADDL <Ws>, WZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 64-bit no memory ordering encoding (sz == 1 && R == 0)

```asm
STTADD <Xs>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDTADD <Xs>, XZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

#### 64-bit release encoding (sz == 1 && R == 1)

```asm
STTADDL <Xs>, [<Xn|SP>]
```

*is equivalent to*

```asm
LDTADDL <Xs>, XZR, [<Xn|SP>]
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Ws>`**: Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Xs>`**: Is the 64-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.

### Operation

The description of [LDTADD, LDTADDA, LDTADDAL, LDTADDL](ldtadd.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [LDTADD, LDTADDA, LDTADDAL, LDTADDL](ldtadd.md) gives the operational information for this instruction.
