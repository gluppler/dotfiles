# PACM — Pointer authentication modifier

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/pacm.html)

This instruction is used to set the value of PSTATE.PACM to 1.

If *FEAT_PAuth_LR* is not implemented, this instruction behaves as a NOP.

### System class (FEAT_PAuth_LR)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0100 (CRm) | 111 (op2) | 11111 |

#### Encoding

```asm
PACM
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_PAuth_LR) then EndOfDecode(Decode_NOP); end;
```

## Operation

```asl
PSTATE.PACM = if IsPACMEnabled() then '1' else '0';
```
