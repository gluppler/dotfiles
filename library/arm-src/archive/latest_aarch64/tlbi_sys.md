# TLBI — TLB invalidate operation

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/tlbi_sys.html)

For more information, see *op0 == 0b01, cache maintenance, TLB maintenance, address translation, prediction restriction, BRBE, Trace Extension, Guarded Control Stack, and FEAT_RME_GPC3 instructions*.

This is an alias of [SYS](sys.md). This means:

- The encodings in this description are named to match the encodings of [SYS](sys.md).
- The description of [SYS](sys.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 0 (L) | 01 | op1 | 100x (CRn) | CRm | op2 | Rt |

#### Encoding

```asm
TLBI <tlbi_op>{, <Xt>}
```

*is equivalent to*

```asm
SYS #<op1>, <Cn>, <Cm>, #<op2>{, <Xt>}
```

*and is the preferred disassembly when `SysOp(op1, CRn, CRm, op2) == Sys_TLBI`.*

## Assembler Symbols

- **`<tlbi_op>`**: Is a TLBI operation name, as listed for the TLBI system instruction group, encoded in "(op1 :: CRn :: CRm :: op2)":

  | op1 | CRn | CRm | op2 | \<tlbi_op\> | Architectural Feature | Description |
  | --- | --- | --- | --- | --- | --- | --- |
  | 000 | 1000 | 0001 | 000 | VMALLE1OS | FEAT_TLBIOS | For more information, see TLBI VMALLE1OS, TLBI VMALLE1OSNXS. |
  | 000 | 1000 | 0001 | 001 | VAE1OS | FEAT_TLBIOS | For more information, see TLBI VAE1OS, TLBI VAE1OSNXS. |
  | 000 | 1000 | 0001 | 010 | ASIDE1OS | FEAT_TLBIOS | For more information, see TLBI ASIDE1OS, TLBI ASIDE1OSNXS. |
  | 000 | 1000 | 0001 | 011 | VAAE1OS | FEAT_TLBIOS | For more information, see TLBI VAAE1OS, TLBI VAAE1OSNXS. |
  | 000 | 1000 | 0001 | 101 | VALE1OS | FEAT_TLBIOS | For more information, see TLBI VALE1OS, TLBI VALE1OSNXS. |
  | 000 | 1000 | 0001 | 111 | VAALE1OS | FEAT_TLBIOS | For more information, see TLBI VAALE1OS, TLBI VAALE1OSNXS. |
  | 000 | 1000 | 0010 | 001 | RVAE1IS | FEAT_TLBIRANGE | For more information, see TLBI RVAE1IS, TLBI RVAE1ISNXS. |
  | 000 | 1000 | 0010 | 011 | RVAAE1IS | FEAT_TLBIRANGE | For more information, see TLBI RVAAE1IS, TLBI RVAAE1ISNXS. |
  | 000 | 1000 | 0010 | 101 | RVALE1IS | FEAT_TLBIRANGE | For more information, see TLBI RVALE1IS, TLBI RVALE1ISNXS. |
  | 000 | 1000 | 0010 | 111 | RVAALE1IS | FEAT_TLBIRANGE | For more information, see TLBI RVAALE1IS, TLBI RVAALE1ISNXS. |
  | 000 | 1000 | 0011 | 000 | VMALLE1IS | - | For more information, see TLBI VMALLE1IS, TLBI VMALLE1ISNXS. |
  | 000 | 1000 | 0011 | 001 | VAE1IS | - | For more information, see TLBI VAE1IS, TLBI VAE1ISNXS. |
  | 000 | 1000 | 0011 | 010 | ASIDE1IS | - | For more information, see TLBI ASIDE1IS, TLBI ASIDE1ISNXS. |
  | 000 | 1000 | 0011 | 011 | VAAE1IS | - | For more information, see TLBI VAAE1IS, TLBI VAAE1ISNXS. |
  | 000 | 1000 | 0011 | 101 | VALE1IS | - | For more information, see TLBI VALE1IS, TLBI VALE1ISNXS. |
  | 000 | 1000 | 0011 | 111 | VAALE1IS | - | For more information, see TLBI VAALE1IS, TLBI VAALE1ISNXS. |
  | 000 | 1000 | 0101 | 001 | RVAE1OS | FEAT_TLBIRANGE | For more information, see TLBI RVAE1OS, TLBI RVAE1OSNXS. |
  | 000 | 1000 | 0101 | 011 | RVAAE1OS | FEAT_TLBIRANGE | For more information, see TLBI RVAAE1OS, TLBI RVAAE1OSNXS. |
  | 000 | 1000 | 0101 | 101 | RVALE1OS | FEAT_TLBIRANGE | For more information, see TLBI RVALE1OS, TLBI RVALE1OSNXS. |
  | 000 | 1000 | 0101 | 111 | RVAALE1OS | FEAT_TLBIRANGE | For more information, see TLBI RVAALE1OS, TLBI RVAALE1OSNXS. |
  | 000 | 1000 | 0110 | 001 | RVAE1 | FEAT_TLBIRANGE | For more information, see TLBI RVAE1, TLBI RVAE1NXS. |
  | 000 | 1000 | 0110 | 011 | RVAAE1 | FEAT_TLBIRANGE | For more information, see TLBI RVAAE1, TLBI RVAAE1NXS. |
  | 000 | 1000 | 0110 | 101 | RVALE1 | FEAT_TLBIRANGE | For more information, see TLBI RVALE1, TLBI RVALE1NXS. |
  | 000 | 1000 | 0110 | 111 | RVAALE1 | FEAT_TLBIRANGE | For more information, see TLBI RVAALE1, TLBI RVAALE1NXS. |
  | 000 | 1000 | 0111 | 000 | VMALLE1 | - | For more information, see TLBI VMALLE1, TLBI VMALLE1NXS. |
  | 000 | 1000 | 0111 | 001 | VAE1 | - | For more information, see TLBI VAE1, TLBI VAE1NXS. |
  | 000 | 1000 | 0111 | 010 | ASIDE1 | - | For more information, see TLBI ASIDE1, TLBI ASIDE1NXS. |
  | 000 | 1000 | 0111 | 011 | VAAE1 | - | For more information, see TLBI VAAE1, TLBI VAAE1NXS. |
  | 000 | 1000 | 0111 | 101 | VALE1 | - | For more information, see TLBI VALE1, TLBI VALE1NXS. |
  | 000 | 1000 | 0111 | 111 | VAALE1 | - | For more information, see TLBI VAALE1, TLBI VAALE1NXS. |
  | 000 | 1001 | 0001 | 000 | VMALLE1OSNXS | FEAT_XS | For more information, see TLBI VMALLE1OS, TLBI VMALLE1OSNXS. |
  | 000 | 1001 | 0001 | 001 | VAE1OSNXS | FEAT_XS | For more information, see TLBI VAE1OS, TLBI VAE1OSNXS. |
  | 000 | 1001 | 0001 | 010 | ASIDE1OSNXS | FEAT_XS | For more information, see TLBI ASIDE1OS, TLBI ASIDE1OSNXS. |
  | 000 | 1001 | 0001 | 011 | VAAE1OSNXS | FEAT_XS | For more information, see TLBI VAAE1OS, TLBI VAAE1OSNXS. |
  | 000 | 1001 | 0001 | 101 | VALE1OSNXS | FEAT_XS | For more information, see TLBI VALE1OS, TLBI VALE1OSNXS. |
  | 000 | 1001 | 0001 | 111 | VAALE1OSNXS | FEAT_XS | For more information, see TLBI VAALE1OS, TLBI VAALE1OSNXS. |
  | 000 | 1001 | 0010 | 001 | RVAE1ISNXS | FEAT_XS | For more information, see TLBI RVAE1IS, TLBI RVAE1ISNXS. |
  | 000 | 1001 | 0010 | 011 | RVAAE1ISNXS | FEAT_XS | For more information, see TLBI RVAAE1IS, TLBI RVAAE1ISNXS. |
  | 000 | 1001 | 0010 | 101 | RVALE1ISNXS | FEAT_XS | For more information, see TLBI RVALE1IS, TLBI RVALE1ISNXS. |
  | 000 | 1001 | 0010 | 111 | RVAALE1ISNXS | FEAT_XS | For more information, see TLBI RVAALE1IS, TLBI RVAALE1ISNXS. |
  | 000 | 1001 | 0011 | 000 | VMALLE1ISNXS | FEAT_XS | For more information, see TLBI VMALLE1IS, TLBI VMALLE1ISNXS. |
  | 000 | 1001 | 0011 | 001 | VAE1ISNXS | FEAT_XS | For more information, see TLBI VAE1IS, TLBI VAE1ISNXS. |
  | 000 | 1001 | 0011 | 010 | ASIDE1ISNXS | FEAT_XS | For more information, see TLBI ASIDE1IS, TLBI ASIDE1ISNXS. |
  | 000 | 1001 | 0011 | 011 | VAAE1ISNXS | FEAT_XS | For more information, see TLBI VAAE1IS, TLBI VAAE1ISNXS. |
  | 000 | 1001 | 0011 | 101 | VALE1ISNXS | FEAT_XS | For more information, see TLBI VALE1IS, TLBI VALE1ISNXS. |
  | 000 | 1001 | 0011 | 111 | VAALE1ISNXS | FEAT_XS | For more information, see TLBI VAALE1IS, TLBI VAALE1ISNXS. |
  | 000 | 1001 | 0101 | 001 | RVAE1OSNXS | FEAT_XS | For more information, see TLBI RVAE1OS, TLBI RVAE1OSNXS. |
  | 000 | 1001 | 0101 | 011 | RVAAE1OSNXS | FEAT_XS | For more information, see TLBI RVAAE1OS, TLBI RVAAE1OSNXS. |
  | 000 | 1001 | 0101 | 101 | RVALE1OSNXS | FEAT_XS | For more information, see TLBI RVALE1OS, TLBI RVALE1OSNXS. |
  | 000 | 1001 | 0101 | 111 | RVAALE1OSNXS | FEAT_XS | For more information, see TLBI RVAALE1OS, TLBI RVAALE1OSNXS. |
  | 000 | 1001 | 0110 | 001 | RVAE1NXS | FEAT_XS | For more information, see TLBI RVAE1, TLBI RVAE1NXS. |
  | 000 | 1001 | 0110 | 011 | RVAAE1NXS | FEAT_XS | For more information, see TLBI RVAAE1, TLBI RVAAE1NXS. |
  | 000 | 1001 | 0110 | 101 | RVALE1NXS | FEAT_XS | For more information, see TLBI RVALE1, TLBI RVALE1NXS. |
  | 000 | 1001 | 0110 | 111 | RVAALE1NXS | FEAT_XS | For more information, see TLBI RVAALE1, TLBI RVAALE1NXS. |
  | 000 | 1001 | 0111 | 000 | VMALLE1NXS | FEAT_XS | For more information, see TLBI VMALLE1, TLBI VMALLE1NXS. |
  | 000 | 1001 | 0111 | 001 | VAE1NXS | FEAT_XS | For more information, see TLBI VAE1, TLBI VAE1NXS. |
  | 000 | 1001 | 0111 | 010 | ASIDE1NXS | FEAT_XS | For more information, see TLBI ASIDE1, TLBI ASIDE1NXS. |
  | 000 | 1001 | 0111 | 011 | VAAE1NXS | FEAT_XS | For more information, see TLBI VAAE1, TLBI VAAE1NXS. |
  | 000 | 1001 | 0111 | 101 | VALE1NXS | FEAT_XS | For more information, see TLBI VALE1, TLBI VALE1NXS. |
  | 000 | 1001 | 0111 | 111 | VAALE1NXS | FEAT_XS | For more information, see TLBI VAALE1, TLBI VAALE1NXS. |
  | 100 | 1000 | 0000 | 001 | IPAS2E1IS | - | For more information, see TLBI IPAS2E1IS, TLBI IPAS2E1ISNXS. |
  | 100 | 1000 | 0000 | 010 | RIPAS2E1IS | FEAT_TLBIRANGE | For more information, see TLBI RIPAS2E1IS, TLBI RIPAS2E1ISNXS. |
  | 100 | 1000 | 0000 | 101 | IPAS2LE1IS | - | For more information, see TLBI IPAS2LE1IS, TLBI IPAS2LE1ISNXS. |
  | 100 | 1000 | 0000 | 110 | RIPAS2LE1IS | FEAT_TLBIRANGE | For more information, see TLBI RIPAS2LE1IS, TLBI RIPAS2LE1ISNXS. |
  | 100 | 1000 | 0001 | 000 | ALLE2OS | FEAT_TLBIOS | For more information, see TLBI ALLE2OS, TLBI ALLE2OSNXS. |
  | 100 | 1000 | 0001 | 001 | VAE2OS | FEAT_TLBIOS | For more information, see TLBI VAE2OS, TLBI VAE2OSNXS. |
  | 100 | 1000 | 0001 | 100 | ALLE1OS | FEAT_TLBIOS | For more information, see TLBI ALLE1OS, TLBI ALLE1OSNXS. |
  | 100 | 1000 | 0001 | 101 | VALE2OS | FEAT_TLBIOS | For more information, see TLBI VALE2OS, TLBI VALE2OSNXS. |
  | 100 | 1000 | 0001 | 110 | VMALLS12E1OS | FEAT_TLBIOS | For more information, see TLBI VMALLS12E1OS, TLBI VMALLS12E1OSNXS. |
  | 100 | 1000 | 0010 | 001 | RVAE2IS | FEAT_TLBIRANGE | For more information, see TLBI RVAE2IS, TLBI RVAE2ISNXS. |
  | 100 | 1000 | 0010 | 010 | VMALLWS2E1IS | FEAT_TLBIW | For more information, see TLBI VMALLWS2E1IS, TLBI VMALLWS2E1ISNXS. |
  | 100 | 1000 | 0010 | 101 | RVALE2IS | FEAT_TLBIRANGE | For more information, see TLBI RVALE2IS, TLBI RVALE2ISNXS. |
  | 100 | 1000 | 0011 | 000 | ALLE2IS | - | For more information, see TLBI ALLE2IS, TLBI ALLE2ISNXS. |
  | 100 | 1000 | 0011 | 001 | VAE2IS | - | For more information, see TLBI VAE2IS, TLBI VAE2ISNXS. |
  | 100 | 1000 | 0011 | 100 | ALLE1IS | - | For more information, see TLBI ALLE1IS, TLBI ALLE1ISNXS. |
  | 100 | 1000 | 0011 | 101 | VALE2IS | - | For more information, see TLBI VALE2IS, TLBI VALE2ISNXS. |
  | 100 | 1000 | 0011 | 110 | VMALLS12E1IS | - | For more information, see TLBI VMALLS12E1IS, TLBI VMALLS12E1ISNXS. |
  | 100 | 1000 | 0100 | 000 | IPAS2E1OS | FEAT_TLBIOS | For more information, see TLBI IPAS2E1OS, TLBI IPAS2E1OSNXS. |
  | 100 | 1000 | 0100 | 001 | IPAS2E1 | - | For more information, see TLBI IPAS2E1, TLBI IPAS2E1NXS. |
  | 100 | 1000 | 0100 | 010 | RIPAS2E1 | FEAT_TLBIRANGE | For more information, see TLBI RIPAS2E1, TLBI RIPAS2E1NXS. |
  | 100 | 1000 | 0100 | 011 | RIPAS2E1OS | FEAT_TLBIRANGE | For more information, see TLBI RIPAS2E1OS, TLBI RIPAS2E1OSNXS. |
  | 100 | 1000 | 0100 | 100 | IPAS2LE1OS | FEAT_TLBIOS | For more information, see TLBI IPAS2LE1OS, TLBI IPAS2LE1OSNXS. |
  | 100 | 1000 | 0100 | 101 | IPAS2LE1 | - | For more information, see TLBI IPAS2LE1, TLBI IPAS2LE1NXS. |
  | 100 | 1000 | 0100 | 110 | RIPAS2LE1 | FEAT_TLBIRANGE | For more information, see TLBI RIPAS2LE1, TLBI RIPAS2LE1NXS. |
  | 100 | 1000 | 0100 | 111 | RIPAS2LE1OS | FEAT_TLBIRANGE | For more information, see TLBI RIPAS2LE1OS, TLBI RIPAS2LE1OSNXS. |
  | 100 | 1000 | 0101 | 001 | RVAE2OS | FEAT_TLBIRANGE | For more information, see TLBI RVAE2OS, TLBI RVAE2OSNXS. |
  | 100 | 1000 | 0101 | 010 | VMALLWS2E1OS | FEAT_TLBIW | For more information, see TLBI VMALLWS2E1OS, TLBI VMALLWS2E1OSNXS. |
  | 100 | 1000 | 0101 | 101 | RVALE2OS | FEAT_TLBIRANGE | For more information, see TLBI RVALE2OS, TLBI RVALE2OSNXS. |
  | 100 | 1000 | 0110 | 001 | RVAE2 | FEAT_TLBIRANGE | For more information, see TLBI RVAE2, TLBI RVAE2NXS. |
  | 100 | 1000 | 0110 | 010 | VMALLWS2E1 | FEAT_TLBIW | For more information, see TLBI VMALLWS2E1, TLBI VMALLWS2E1NXS. |
  | 100 | 1000 | 0110 | 101 | RVALE2 | FEAT_TLBIRANGE | For more information, see TLBI RVALE2, TLBI RVALE2NXS. |
  | 100 | 1000 | 0111 | 000 | ALLE2 | - | For more information, see TLBI ALLE2, TLBI ALLE2NXS. |
  | 100 | 1000 | 0111 | 001 | VAE2 | - | For more information, see TLBI VAE2, TLBI VAE2NXS. |
  | 100 | 1000 | 0111 | 100 | ALLE1 | - | For more information, see TLBI ALLE1, TLBI ALLE1NXS. |
  | 100 | 1000 | 0111 | 101 | VALE2 | - | For more information, see TLBI VALE2, TLBI VALE2NXS. |
  | 100 | 1000 | 0111 | 110 | VMALLS12E1 | - | For more information, see TLBI VMALLS12E1, TLBI VMALLS12E1NXS. |
  | 100 | 1001 | 0000 | 001 | IPAS2E1ISNXS | FEAT_XS | For more information, see TLBI IPAS2E1IS, TLBI IPAS2E1ISNXS. |
  | 100 | 1001 | 0000 | 010 | RIPAS2E1ISNXS | FEAT_XS | For more information, see TLBI RIPAS2E1IS, TLBI RIPAS2E1ISNXS. |
  | 100 | 1001 | 0000 | 101 | IPAS2LE1ISNXS | FEAT_XS | For more information, see TLBI IPAS2LE1IS, TLBI IPAS2LE1ISNXS. |
  | 100 | 1001 | 0000 | 110 | RIPAS2LE1ISNXS | FEAT_XS | For more information, see TLBI RIPAS2LE1IS, TLBI RIPAS2LE1ISNXS. |
  | 100 | 1001 | 0001 | 000 | ALLE2OSNXS | FEAT_XS | For more information, see TLBI ALLE2OS, TLBI ALLE2OSNXS. |
  | 100 | 1001 | 0001 | 001 | VAE2OSNXS | FEAT_XS | For more information, see TLBI VAE2OS, TLBI VAE2OSNXS. |
  | 100 | 1001 | 0001 | 100 | ALLE1OSNXS | FEAT_XS | For more information, see TLBI ALLE1OS, TLBI ALLE1OSNXS. |
  | 100 | 1001 | 0001 | 101 | VALE2OSNXS | FEAT_XS | For more information, see TLBI VALE2OS, TLBI VALE2OSNXS. |
  | 100 | 1001 | 0001 | 110 | VMALLS12E1OSNXS | FEAT_XS | For more information, see TLBI VMALLS12E1OS, TLBI VMALLS12E1OSNXS. |
  | 100 | 1001 | 0010 | 001 | RVAE2ISNXS | FEAT_XS | For more information, see TLBI RVAE2IS, TLBI RVAE2ISNXS. |
  | 100 | 1001 | 0010 | 010 | VMALLWS2E1ISNXS | FEAT_TLBIW | For more information, see TLBI VMALLWS2E1IS, TLBI VMALLWS2E1ISNXS. |
  | 100 | 1001 | 0010 | 101 | RVALE2ISNXS | FEAT_XS | For more information, see TLBI RVALE2IS, TLBI RVALE2ISNXS. |
  | 100 | 1001 | 0011 | 000 | ALLE2ISNXS | FEAT_XS | For more information, see TLBI ALLE2IS, TLBI ALLE2ISNXS. |
  | 100 | 1001 | 0011 | 001 | VAE2ISNXS | FEAT_XS | For more information, see TLBI VAE2IS, TLBI VAE2ISNXS. |
  | 100 | 1001 | 0011 | 100 | ALLE1ISNXS | FEAT_XS | For more information, see TLBI ALLE1IS, TLBI ALLE1ISNXS. |
  | 100 | 1001 | 0011 | 101 | VALE2ISNXS | FEAT_XS | For more information, see TLBI VALE2IS, TLBI VALE2ISNXS. |
  | 100 | 1001 | 0011 | 110 | VMALLS12E1ISNXS | FEAT_XS | For more information, see TLBI VMALLS12E1IS, TLBI VMALLS12E1ISNXS. |
  | 100 | 1001 | 0100 | 000 | IPAS2E1OSNXS | FEAT_XS | For more information, see TLBI IPAS2E1OS, TLBI IPAS2E1OSNXS. |
  | 100 | 1001 | 0100 | 001 | IPAS2E1NXS | FEAT_XS | For more information, see TLBI IPAS2E1, TLBI IPAS2E1NXS. |
  | 100 | 1001 | 0100 | 010 | RIPAS2E1NXS | FEAT_XS | For more information, see TLBI RIPAS2E1, TLBI RIPAS2E1NXS. |
  | 100 | 1001 | 0100 | 011 | RIPAS2E1OSNXS | FEAT_XS | For more information, see TLBI RIPAS2E1OS, TLBI RIPAS2E1OSNXS. |
  | 100 | 1001 | 0100 | 100 | IPAS2LE1OSNXS | FEAT_XS | For more information, see TLBI IPAS2LE1OS, TLBI IPAS2LE1OSNXS. |
  | 100 | 1001 | 0100 | 101 | IPAS2LE1NXS | FEAT_XS | For more information, see TLBI IPAS2LE1, TLBI IPAS2LE1NXS. |
  | 100 | 1001 | 0100 | 110 | RIPAS2LE1NXS | FEAT_XS | For more information, see TLBI RIPAS2LE1, TLBI RIPAS2LE1NXS. |
  | 100 | 1001 | 0100 | 111 | RIPAS2LE1OSNXS | FEAT_XS | For more information, see TLBI RIPAS2LE1OS, TLBI RIPAS2LE1OSNXS. |
  | 100 | 1001 | 0101 | 001 | RVAE2OSNXS | FEAT_XS | For more information, see TLBI RVAE2OS, TLBI RVAE2OSNXS. |
  | 100 | 1001 | 0101 | 010 | VMALLWS2E1OSNXS | FEAT_TLBIW | For more information, see TLBI VMALLWS2E1OS, TLBI VMALLWS2E1OSNXS. |
  | 100 | 1001 | 0101 | 101 | RVALE2OSNXS | FEAT_XS | For more information, see TLBI RVALE2OS, TLBI RVALE2OSNXS. |
  | 100 | 1001 | 0110 | 001 | RVAE2NXS | FEAT_XS | For more information, see TLBI RVAE2, TLBI RVAE2NXS. |
  | 100 | 1001 | 0110 | 010 | VMALLWS2E1NXS | FEAT_TLBIW | For more information, see TLBI VMALLWS2E1, TLBI VMALLWS2E1NXS. |
  | 100 | 1001 | 0110 | 101 | RVALE2NXS | FEAT_XS | For more information, see TLBI RVALE2, TLBI RVALE2NXS. |
  | 100 | 1001 | 0111 | 000 | ALLE2NXS | FEAT_XS | For more information, see TLBI ALLE2, TLBI ALLE2NXS. |
  | 100 | 1001 | 0111 | 001 | VAE2NXS | FEAT_XS | For more information, see TLBI VAE2, TLBI VAE2NXS. |
  | 100 | 1001 | 0111 | 100 | ALLE1NXS | FEAT_XS | For more information, see TLBI ALLE1, TLBI ALLE1NXS. |
  | 100 | 1001 | 0111 | 101 | VALE2NXS | FEAT_XS | For more information, see TLBI VALE2, TLBI VALE2NXS. |
  | 100 | 1001 | 0111 | 110 | VMALLS12E1NXS | FEAT_XS | For more information, see TLBI VMALLS12E1, TLBI VMALLS12E1NXS. |
  | 110 | 1000 | 0001 | 000 | ALLE3OS | FEAT_TLBIOS | For more information, see TLBI ALLE3OS, TLBI ALLE3OSNXS. |
  | 110 | 1000 | 0001 | 001 | VAE3OS | FEAT_TLBIOS | For more information, see TLBI VAE3OS, TLBI VAE3OSNXS. |
  | 110 | 1000 | 0001 | 100 | PAALLOS | FEAT_RME | For more information, see TLBI PAALLOS. |
  | 110 | 1000 | 0001 | 101 | VALE3OS | FEAT_TLBIOS | For more information, see TLBI VALE3OS, TLBI VALE3OSNXS. |
  | 110 | 1000 | 0010 | 001 | RVAE3IS | FEAT_TLBIRANGE | For more information, see TLBI RVAE3IS, TLBI RVAE3ISNXS. |
  | 110 | 1000 | 0010 | 101 | RVALE3IS | FEAT_TLBIRANGE | For more information, see TLBI RVALE3IS, TLBI RVALE3ISNXS. |
  | 110 | 1000 | 0011 | 000 | ALLE3IS | - | For more information, see TLBI ALLE3IS, TLBI ALLE3ISNXS. |
  | 110 | 1000 | 0011 | 001 | VAE3IS | - | For more information, see TLBI VAE3IS, TLBI VAE3ISNXS. |
  | 110 | 1000 | 0011 | 101 | VALE3IS | - | For more information, see TLBI VALE3IS, TLBI VALE3ISNXS. |
  | 110 | 1000 | 0100 | 011 | RPAOS | FEAT_RME | For more information, see TLBI RPAOS. |
  | 110 | 1000 | 0100 | 111 | RPALOS | FEAT_RME | For more information, see TLBI RPALOS. |
  | 110 | 1000 | 0101 | 001 | RVAE3OS | FEAT_TLBIRANGE | For more information, see TLBI RVAE3OS, TLBI RVAE3OSNXS. |
  | 110 | 1000 | 0101 | 101 | RVALE3OS | FEAT_TLBIRANGE | For more information, see TLBI RVALE3OS, TLBI RVALE3OSNXS. |
  | 110 | 1000 | 0110 | 001 | RVAE3 | FEAT_TLBIRANGE | For more information, see TLBI RVAE3, TLBI RVAE3NXS. |
  | 110 | 1000 | 0110 | 101 | RVALE3 | FEAT_TLBIRANGE | For more information, see TLBI RVALE3, TLBI RVALE3NXS. |
  | 110 | 1000 | 0111 | 000 | ALLE3 | - | For more information, see TLBI ALLE3, TLBI ALLE3NXS. |
  | 110 | 1000 | 0111 | 001 | VAE3 | - | For more information, see TLBI VAE3, TLBI VAE3NXS. |
  | 110 | 1000 | 0111 | 100 | PAALL | FEAT_RME | For more information, see TLBI PAALL. |
  | 110 | 1000 | 0111 | 101 | VALE3 | - | For more information, see TLBI VALE3, TLBI VALE3NXS. |
  | 110 | 1001 | 0001 | 000 | ALLE3OSNXS | FEAT_XS | For more information, see TLBI ALLE3OS, TLBI ALLE3OSNXS. |
  | 110 | 1001 | 0001 | 001 | VAE3OSNXS | FEAT_XS | For more information, see TLBI VAE3OS, TLBI VAE3OSNXS. |
  | 110 | 1001 | 0001 | 101 | VALE3OSNXS | FEAT_XS | For more information, see TLBI VALE3OS, TLBI VALE3OSNXS. |
  | 110 | 1001 | 0010 | 001 | RVAE3ISNXS | FEAT_XS | For more information, see TLBI RVAE3IS, TLBI RVAE3ISNXS. |
  | 110 | 1001 | 0010 | 101 | RVALE3ISNXS | FEAT_XS | For more information, see TLBI RVALE3IS, TLBI RVALE3ISNXS. |
  | 110 | 1001 | 0011 | 000 | ALLE3ISNXS | FEAT_XS | For more information, see TLBI ALLE3IS, TLBI ALLE3ISNXS. |
  | 110 | 1001 | 0011 | 001 | VAE3ISNXS | FEAT_XS | For more information, see TLBI VAE3IS, TLBI VAE3ISNXS. |
  | 110 | 1001 | 0011 | 101 | VALE3ISNXS | FEAT_XS | For more information, see TLBI VALE3IS, TLBI VALE3ISNXS. |
  | 110 | 1001 | 0101 | 001 | RVAE3OSNXS | FEAT_XS | For more information, see TLBI RVAE3OS, TLBI RVAE3OSNXS. |
  | 110 | 1001 | 0101 | 101 | RVALE3OSNXS | FEAT_XS | For more information, see TLBI RVALE3OS, TLBI RVALE3OSNXS. |
  | 110 | 1001 | 0110 | 001 | RVAE3NXS | FEAT_XS | For more information, see TLBI RVAE3, TLBI RVAE3NXS. |
  | 110 | 1001 | 0110 | 101 | RVALE3NXS | FEAT_XS | For more information, see TLBI RVALE3, TLBI RVALE3NXS. |
  | 110 | 1001 | 0111 | 000 | ALLE3NXS | FEAT_XS | For more information, see TLBI ALLE3, TLBI ALLE3NXS. |
  | 110 | 1001 | 0111 | 001 | VAE3NXS | FEAT_XS | For more information, see TLBI VAE3, TLBI VAE3NXS. |
  | 110 | 1001 | 0111 | 101 | VALE3NXS | FEAT_XS | For more information, see TLBI VALE3, TLBI VALE3NXS. |
- **`<Xt>`**: Is the 64-bit name of the optional general-purpose source register, defaulting to '11111', encoded in the "Rt" field.

### Operation

The description of [SYS](sys.md) gives the operational pseudocode for this instruction.
