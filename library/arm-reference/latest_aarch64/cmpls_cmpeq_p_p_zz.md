# CMPLS (vectors) — Compare unsigned lower than or same as vector, setting the condition flags

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cmpls_cmpeq_p_p_zz.html)

This instruction compares Active unsigned integer elements in the first source vector being lower than or the same as the corresponding unsigned elements in the second source vector, and places the boolean results of the comparison in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

This is a pseudo-instruction of [CMP\<cc\> (vectors)](cmpeq_p_p_zz.md). This means:

- The encodings in this description are named to match the encodings of [CMP\<cc\> (vectors)](cmpeq_p_p_zz.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [CMP\<cc\> (vectors)](cmpeq_p_p_zz.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Higher or same class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15 | 14 | 13 | 12..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 0 | size | 0 | Zm | 0 (op) | 0 | 0 (o2) | Pg | Zn | 0 (ne) | Pd |

#### Encoding

```asm
CMPLS <Pd>.<T>, <Pg>/Z, <Zm>.<T>, <Zn>.<T>
```

*is equivalent to*

```asm
CMPHS <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>
```

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.

### Operation

The description of [CMP\<cc\> (vectors)](cmpeq_p_p_zz.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [CMP\<cc\> (vectors)](cmpeq_p_p_zz.md) gives the operational information for this instruction.
