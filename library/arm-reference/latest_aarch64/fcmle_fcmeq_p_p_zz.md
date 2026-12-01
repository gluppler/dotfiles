# FCMLE (vectors) — Floating-point compare less than or equal to vector

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fcmle_fcmeq_p_p_zz.html)

This instruction compares Active floating-point elements in the first source vector being less than or equal to the corresponding elements in the second source vector, and places the boolean results of the comparison in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction does not set the condition flags.

This is a pseudo-instruction of [FCM\<cc\> (vectors)](fcmeq_p_p_zz.md). This means:

- The encodings in this description are named to match the encodings of [FCM\<cc\> (vectors)](fcmeq_p_p_zz.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [FCM\<cc\> (vectors)](fcmeq_p_p_zz.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Greater than or equal class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15 | 14 | 13 | 12..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 0 | Zm | 0 (op) | 1 | 0 (cmph) | Pg | Zn | 0 (cmpl) | Pd |

#### Encoding

```asm
FCMLE <Pd>.<T>, <Pg>/Z, <Zm>.<T>, <Zn>.<T>
```

*is equivalent to*

```asm
FCMGE <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>
```

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.

### Operation

The description of [FCM\<cc\> (vectors)](fcmeq_p_p_zz.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [FCM\<cc\> (vectors)](fcmeq_p_p_zz.md) gives the operational information for this instruction.
