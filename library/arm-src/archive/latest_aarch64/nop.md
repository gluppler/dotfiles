# NOP — No operation

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/nop.html)

This instruction does nothing, other than advance the value of the program counter by 4. This instruction can be used for instruction alignment purposes.

> #### Note
>
> The timing effects of including a `NOP` instruction in a program are not guaranteed. It can increase execution time, leave it unchanged, or even reduce it. Therefore, `NOP` instructions are not suitable for timing loops.

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0000 (CRm) | 000 (op2) | 11111 |

#### Encoding

```asm
NOP
```

#### Decode

```asl
// Empty.
```

## Operation

```asl
return; // Do nothing
```
