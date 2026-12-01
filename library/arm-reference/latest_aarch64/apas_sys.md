# APAS — Associate physical address space

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/apas_sys.html)

This instruction associates a physical address space with a memory-mapped location that is protected by a memory-side physical address space filter.

For more information, see APAS, Associate PA space.

This is an alias of [SYS](sys.md). This means:

- The encodings in this description are named to match the encodings of [SYS](sys.md).
- The description of [SYS](sys.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### System class (FEAT_RME_GPC3)

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 0 (L) | 01 | 110 (op1) | 0111 (CRn) | 0000 (CRm) | 000 (op2) | Rt |

#### Encoding

```asm
APAS <Xt>
```

*is equivalent to*

```asm
SYS #6, C7, C0, #0, <Xt>
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rt" field.

### Operation

The description of [SYS](sys.md) gives the operational pseudocode for this instruction.
