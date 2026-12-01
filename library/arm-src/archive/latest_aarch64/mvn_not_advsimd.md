# MVN — Bitwise NOT (vector)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mvn_not_advsimd.html)

This instruction reads each vector element from the source SIMD&FP register, places the inverse of each value into a vector, and writes the vector to the destination SIMD&FP register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This is an alias of [NOT](not_advsimd.md). This means:

- The encodings in this description are named to match the encodings of [NOT](not_advsimd.md).
- The description of [NOT](not_advsimd.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Vector class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21..17 | 16..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 1 (U) | 0 | 111 | 0 | 00 (size) | 10000 | 00101 (opcode) | 10 | Rn | Rd |

#### Encoding

```asm
MVN <Vd>.<T>, <Vn>.<T>
```

*is equivalent to*

```asm
NOT <Vd>.<T>, <Vn>.<T>
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<T>`**: Is an arrangement specifier, encoded in "Q":

  | Q | \<T\> |
  | --- | --- |
  | 0 | 8B |
  | 1 | 16B |
- **`<Vn>`**: Is the name of the SIMD&FP source register, encoded in the "Rn" field.

### Operation

The description of [NOT](not_advsimd.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [NOT](not_advsimd.md) gives the operational information for this instruction.
