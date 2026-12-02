# MOVT (scalar to table) — Move 8 bytes from general-purpose register to ZT0

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/movt_zt_r.html)

This instruction moves 8 bytes to the ZT0 register at the byte offset specified by the immediate index from a general-purpose register. This instruction is **UNDEFINED** in Non-debug state.

### SME2 class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..18 | 17 | 16..15 | 14..12 | 11..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0010011 | 1 | 00 | off3 | 0011111 (opc) | Rt |

#### Encoding

```asm
MOVT ZT0[<offs>], <Xt>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) || !Halted() then EndOfDecode(Decode_UNDEF); end;
let t : integer = UInt(Rt);
let offset : integer = UInt(off3);
```

## Assembler Symbols

- **`<offs>`**: Is the immediate byte offset, a multiple of 8 in the range of 0 to 56, encoded in the "off3" field as \<offs\>/8.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.

## Operation

```asl
CheckSMEEnabled();
CheckSMEZT0Enabled();
var result : bits(512) = ZT0{512}();
result[offset*:64] = X{64}(t);
ZT0{512}() = result;
```
