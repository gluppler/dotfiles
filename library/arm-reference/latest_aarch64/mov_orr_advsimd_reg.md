# MOV (vector) — Move vector

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_orr_advsimd_reg.html)

This instruction copies the vector in the source SIMD&FP register into the destination SIMD&FP register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This is an alias of [ORR (vector, register)](orr_advsimd_reg.md). This means:

- The encodings in this description are named to match the encodings of [ORR (vector, register)](orr_advsimd_reg.md).
- The description of [ORR (vector, register)](orr_advsimd_reg.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Three registers of the same type class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21 | 20..16 | 15..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0 (U) | 0 | 111 | 0 | 10 (size) | 1 | Rm | 00011 (opcode) | 1 | Rn | Rd |

#### Encoding

```asm
MOV <Vd>.<T>, <Vn>.<T>
```

*is equivalent to*

```asm
ORR <Vd>.<T>, <Vn>.<T>, <Vn>.<T>
```

*and is the preferred disassembly when `Rm == Rn`.*

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<T>`**: Is an arrangement specifier, encoded in "Q":

  | Q | \<T\> |
  | --- | --- |
  | 0 | 8B |
  | 1 | 16B |
- **`<Vn>`**: Is the name of the SIMD&FP source register, encoded in the "Rn" field.

### Operation

The description of [ORR (vector, register)](orr_advsimd_reg.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [ORR (vector, register)](orr_advsimd_reg.md) gives the operational information for this instruction.
