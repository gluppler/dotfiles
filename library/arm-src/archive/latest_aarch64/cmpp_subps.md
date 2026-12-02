# CMPP — Compare with tag

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cmpp_subps.html)

This instruction subtracts the 56-bit address held in the second source register from the 56-bit address held in the first source register, updates the condition flags based on the result of the subtraction, and discards the result.

This is an alias of [SUBPS](subps.md). This means:

- The encodings in this description are named to match the encodings of [SUBPS](subps.md).
- The description of [SUBPS](subps.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Integer class (FEAT_MTE)

| 31 | 30 | 29 | 28 | 27..25 | 24..21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 0 | 1 (S) | 1 | 101 | 0110 | Rm | 000000 (opcode) | Rn | 11111 (Rd) |

#### Encoding

```asm
CMPP <Xn|SP>, <Xm|SP>
```

*is equivalent to*

```asm
SUBPS XZR, <Xn|SP>, <Xm|SP>
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Xn|SP>`**: Is the 64-bit name of the first source general-purpose register or stack pointer, encoded in the "Rn" field.
- **`<Xm|SP>`**: Is the 64-bit name of the second general-purpose source register or stack pointer, encoded in the "Rm" field.

### Operation

The description of [SUBPS](subps.md) gives the operational pseudocode for this instruction.
