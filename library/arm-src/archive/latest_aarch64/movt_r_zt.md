# MOVT (table to scalar) — Move 8 bytes from ZT0 to general-purpose register

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/movt_r_zt.html)

This instruction moves 8 bytes to a general-purpose register from the ZT0 register at the byte offset specified by the immediate index. This instruction is **UNDEFINED** in Non-debug state.

### SME2 class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..18 | 17 | 16..15 | 14..12 | 11..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0010011 | 0 | 00 | off3 | 0011111 (opc) | Rt |

#### Encoding

```asm
MOVT <Xt>, ZT0[<offs>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) || !Halted() then EndOfDecode(Decode_UNDEF); end;
let t : integer = UInt(Rt);
let offset : integer = UInt(off3);
```

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.
- **`<offs>`**: Is the immediate byte offset, a multiple of 8 in the range of 0 to 56, encoded in the "off3" field as \<offs\>/8.

## Operation

```asl
CheckSMEEnabled();
CheckSMEZT0Enabled();
let operand : bits(512) = ZT0{512}();
X{64}(t) = operand[offset*:64];
```
