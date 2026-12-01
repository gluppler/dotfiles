# TRCIT — Trace instrumentation

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/trcit_sys.html)

This instruction generates an instrumentation trace packet that contains the value of the provided register.

For more information, see TRCIT, Trace Instrumentation.

This is an alias of [SYS](sys.md). This means:

- The encodings in this description are named to match the encodings of [SYS](sys.md).
- The description of [SYS](sys.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### System class (FEAT_ITE)

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 0 (L) | 01 | 011 (op1) | 0111 (CRn) | 0010 (CRm) | 111 (op2) | Rt |

#### Encoding

```asm
TRCIT <Xt>
```

*is equivalent to*

```asm
SYS #3, C7, C2, #7, <Xt>
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rt" field.

### Operation

The description of [SYS](sys.md) gives the operational pseudocode for this instruction.
