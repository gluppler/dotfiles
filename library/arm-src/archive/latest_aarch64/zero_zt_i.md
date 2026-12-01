# ZERO (table) — Zero ZT0

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/zero_zt_i.html)

This instruction zeroes all bytes of the ZT0 register.

This instruction does not require the PE to be in Streaming SVE mode, and it is expected that this instruction will not experience a significant slowdown due to contention with other PEs that are executing in Streaming SVE mode.

### SME2 class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..18 | 17..4 | 3..0 |
| --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0010010 | 00000000000000 | 0001 (opc) |

#### Encoding

```asm
ZERO { ZT0 }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
```

## Operation

```asl
CheckSMEEnabled();
CheckSMEZT0Enabled();
ZT0{512}() = Zeros{512};
```
