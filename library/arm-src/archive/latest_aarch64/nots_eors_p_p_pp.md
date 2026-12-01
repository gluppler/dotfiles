# NOTS — Bitwise invert predicate, setting the condition flags

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/nots_eors_p_p_pp.html)

This instruction performs a bitwise invert of each Active element of the source predicate, and places the results in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

This is an alias of [EORS](eors_p_p_pp.md). This means:

- The encodings in this description are named to match the encodings of [EORS](eors_p_p_pp.md).
- The description of [EORS](eors_p_p_pp.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Setting the condition flags class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21..20 | 19..16 | 15..14 | 13..10 | 9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | 0 (op) | 1 (S) | 00 | Pm | 01 | Pg | 1 (o2) | Pn | 0 (o3) | Pd |

#### Encoding

```asm
NOTS <Pd>.B, <Pg>/Z, <Pn>.B
```

*is equivalent to*

```asm
EORS <Pd>.B, <Pg>/Z, <Pn>.B, <Pg>.B
```

*and is the preferred disassembly when `Pm == Pg`.*

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.
- **`<Pg>`**: Is the name of the governing scalable predicate register, encoded in the "Pg" field.
- **`<Pn>`**: Is the name of the source scalable predicate register, encoded in the "Pn" field.

### Operation

The description of [EORS](eors_p_p_pp.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [EORS](eors_p_p_pp.md) gives the operational information for this instruction.
