# CLRBHB — Clear branch history

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/clrbhb.html)

This instruction can be used to clear the branch history.

For more information, see *Branch history*.

### System class (FEAT_CLRBHB)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0010 (CRm) | 110 (op2) | 11111 |

#### Encoding

```asm
CLRBHB
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_CLRBHB) then EndOfDecode(Decode_NOP); end;
```

## Operation

```asl
Hint_CLRBHB();
```
