# MOVT (vector to table) — Move vector register to ZT0

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/movt_zt_z.html)

This instruction copies the source vector register to ZT0 at the vector length offset specified by the immediate index. When the index is zero, the instruction writes zeros to the most significant (512-VL) bits of the ZT0 register. When the index is not zero, the unindexed portions of ZT0 remain unchanged.

This instruction is unpredicated.

### SME2 class (FEAT_SME_LUTv2)

| 31 | 30..29 | 28..25 | 24..18 | 17 | 16..15 | 14 | 13..12 | 11..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0010011 | 1 | 10 | 0 | off2 | 0011111 (opc) | Zt |

#### Encoding

```asm
MOVT ZT0{[<offs>, MUL VL]}, <Zt>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME_LUTv2) then EndOfDecode(Decode_UNDEF); end;
let t : integer = UInt(Zt);
let imm : integer = UInt(off2);
```

## Assembler Symbols

- **`<offs>`**: Is the vector length offset, in the range 0 to 3, defaulting to 0 when omitted, encoded in the "off2" field.
- **`<Zt>`**: Is the name of the scalable vector register to be transferred, encoded in the "Zt" field.

## Operation

```asl
CheckStreamingSVEEnabled();
CheckSMEZT0Enabled();
let VL : integer{} = CurrentVL();
let tsize : integer{} = (if VL <= 512 then VL else 512) as integer{128, 256, 512};
let offset : integer = imm MOD (512 DIV tsize);
var result : bits(512) = if imm == 0 then Zeros{512} else ZT0{512}();
result[offset*:tsize] = Z{VL}(t)[tsize-1:0];
ZT0{512}() = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
