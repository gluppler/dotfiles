# AXFLAG — Convert floating-point condition flags from Arm to external format

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/axflag.html)

This instruction converts the state of the PSTATE.{N,Z,C,V} flags from a form representing the result of an Arm floating-point scalar compare instruction to an alternative representation required by some software.

### System class (FEAT_FlagM2)

| 31..29 | 28..26 | 25..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100000 | 000 (op1) | 0100 | (0)(0)(0)(0) (CRm) | 010 (op2) | 11111 (Rt) |

#### Encoding

```asm
AXFLAG
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_FlagM2) then EndOfDecode(Decode_UNDEF); end;
```

## Operation

```asl
let z : bit = PSTATE.Z OR PSTATE.V;
let c : bit = PSTATE.C AND NOT PSTATE.V;

PSTATE.[N,Z,C,V] = '0' :: z :: c :: '0';
```
