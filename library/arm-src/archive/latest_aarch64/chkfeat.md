# CHKFEAT — Check feature status

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/chkfeat.html)

This instruction indicates the status of features. For more information, see *Check Feature*.

If *FEAT_CHK* is not implemented, this instruction executes as a `NOP`.

### System class (FEAT_CHK)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0101 (CRm) | 000 (op2) | 11111 |

#### Encoding

```asm
CHKFEAT X16
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_CHK) then EndOfDecode(Decode_NOP); end;
```

## Operation

```asl
X{64}(16) = AArch64_ChkFeat(X{64}(16));
```
