# XAFLAG — Convert floating-point condition flags from external format to Arm format

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/xaflag.html)

This instruction converts the state of the PSTATE.{N,Z,C,V} flags from an alternative representation required by some software to a form representing the result of an Arm floating-point scalar compare instruction.

### System class (FEAT_FlagM2)

| 31..29 | 28..26 | 25..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100000 | 000 (op1) | 0100 | (0)(0)(0)(0) (CRm) | 001 (op2) | 11111 (Rt) |

#### Encoding

```asm
XAFLAG
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_FlagM2) then EndOfDecode(Decode_UNDEF); end;
```

## Operation

```asl
let n : bit = NOT PSTATE.C AND NOT PSTATE.Z;
let z : bit = PSTATE.Z AND PSTATE.C;
let c : bit = PSTATE.C OR PSTATE.Z;
let v : bit = NOT PSTATE.C AND PSTATE.Z;

PSTATE.N = n;
PSTATE.Z = z;
PSTATE.C = c;
PSTATE.V = v;
```
