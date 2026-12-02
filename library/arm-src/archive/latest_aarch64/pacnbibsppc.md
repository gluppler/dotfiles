# PACNBIBSPPC — Pointer Authentication Code for return address, using key B, not a branch target

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/pacnbibsppc.html)

This instruction calculates and inserts a Pointer Authentication Code for an instruction address, using two modifiers and key B.

The address is in X30.

The first modifier is in SP.

The second modifier is the value of PC.

### Integer class (FEAT_PAuth_LR)

| 31 | 30 | 29 | 28 | 27..25 | 24..21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 1 | 0 (S) | 1 | 101 | 0110 | 00001 (opcode2) | 100001 (opcode) | 11111 (Rn) | 11110 (Rd) |

#### Encoding

```asm
PACNBIBSPPC
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_PAuth_LR) then EndOfDecode(Decode_UNDEF); end;

let d : integer = 30;
```

## Operation

```asl
X{64}(d) = AddPACIB2(X{64}(d), SP{64}(), PC64());
```
