# MOV (predicate, merging) — Move predicates (merging)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_sel_p_p_pp.html)

This instruction reads Active elements from the source predicate and places those elements in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register remain unmodified. This instruction does not set the condition flags.

This is an alias of [SEL (predicates)](sel_p_p_pp.md). This means:

- The encodings in this description are named to match the encodings of [SEL (predicates)](sel_p_p_pp.md).
- The description of [SEL (predicates)](sel_p_p_pp.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21..20 | 19..16 | 15..14 | 13..10 | 9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | 0 (op) | 0 (S) | 00 | Pm | 01 | Pg | 1 (o2) | Pn | 1 (o3) | Pd |

#### Encoding

```asm
MOV <Pd>.B, <Pg>/M, <Pn>.B
```

*is equivalent to*

```asm
SEL <Pd>.B, <Pg>, <Pn>.B, <Pd>.B
```

*and is the preferred disassembly when `Pd == Pm`.*

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.
- **`<Pg>`**: Is the name of the governing scalable predicate register, encoded in the "Pg" field.
- **`<Pn>`**: Is the name of the source scalable predicate register, encoded in the "Pn" field.

### Operation

The description of [SEL (predicates)](sel_p_p_pp.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [SEL (predicates)](sel_p_p_pp.md) gives the operational information for this instruction.
