# LDGM — Load tag multiple

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldgm.html)

This instruction reads a naturally aligned block of N Allocation Tags, where the size of N is identified in GMID_EL1.BS, and writes the Allocation Tag read from address A to the destination register at 4*A\<7:4\>+3:4*A\<7:4\>. Bits of the destination register not written with an Allocation Tag are set to 0.

If the value of HCR_EL2.TGE is 0 and the Effective value of SCTLR2_EL1.GM0 is 0, this instruction is **UNDEFINED** at EL0.

If the value of HCR_EL2.TGE is 1 and the Effective value of SCTLR2_EL2.GM0 is 0, this instruction is **UNDEFINED** at EL0.

This instruction generates an Unchecked access.

### Integer class (FEAT_MTE2)

| 31..28 | 27 | 26 | 25 | 24 | 23..22 | 21 | 20..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1101 | 1 | 0 | 0 | 1 | 11 (opc) | 1 | 000000000 (imm9) | 00 (op2) | Rn | Rt |

#### Encoding

```asm
LDGM <Xt>, [<Xn|SP>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_MTE2) then EndOfDecode(Decode_UNDEF); end;
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);
```

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
if PSTATE.EL == EL0 && !IsGMEnabledAtEL0() then Undefined(); end;

var data : bits(64) = Zeros{};
var address : bits(64);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

let size : integer{} = 4 * 2 ^ UInt(GMID_EL1().BS);
address = AlignDownSize(address, size);
let count : integer = size >> LOG2_TAG_GRANULE;
var index : integer = UInt(address[LOG2_TAG_GRANULE+3:LOG2_TAG_GRANULE]);
let stzgm : boolean = FALSE;
let accdesc : AccessDescriptor = CreateAccDescLDGSTG(MemOp_LOAD, stzgm, t);

for i = 0 to count-1 do
    let tag : bits(4) = AArch64_MemTag(address, accdesc);
    data[index*:4] = tag;
    address = AddressIncrement(address, TAG_GRANULE, accdesc);
    index = index + 1;
end;

X{64}(t) = data;
```
