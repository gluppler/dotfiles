# STZGM — Store Allocation Tag and zero multiple

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stzgm.html)

This instruction writes a naturally aligned block of N Allocation Tags and stores zero to the associated data locations, where the size of N is identified in DCZID_EL0.BS, and the Allocation Tag is taken from the source register bits\<3:0\>.

If the value of HCR_EL2.TGE is 0 and the Effective value of SCTLR2_EL1.GM0 is 0, this instruction is **UNDEFINED** at EL0.

If the value of HCR_EL2.TGE is 1 and the Effective value of SCTLR2_EL2.GM0 is 0, this instruction is **UNDEFINED** at EL0.

This instruction generates an Unchecked access.

### Integer class (FEAT_MTE2)

| 31..28 | 27 | 26 | 25 | 24 | 23..22 | 21 | 20..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1101 | 1 | 0 | 0 | 1 | 00 (opc) | 1 | 000000000 (imm9) | 00 (op2) | Rn | Rt |

#### Encoding

```asm
STZGM <Xt>, [<Xn|SP>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_MTE2) then EndOfDecode(Decode_UNDEF); end;
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);
```

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
if !IsGMEnabledAtEL0() && PSTATE.EL == EL0 then Undefined(); end;

let data : bits(64) = X{64}(t);
let tag : bits(4) = data[3:0];
var address : bits(64);
if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

let size : integer{} = 4 * 2 ^ UInt(DCZID_EL0().BS);
address = AlignDownSize(address, size);
let count : integer = size >> LOG2_TAG_GRANULE;
let stzgm : boolean = TRUE;
let accdesc : AccessDescriptor = CreateAccDescLDGSTG(MemOp_STORE, stzgm, t);

for i = 0 to count-1 do
    AArch64_MemTag(address, accdesc) = tag;
    Mem{8*TAG_GRANULE}(address, accdesc) = Zeros{8*TAG_GRANULE};
    address = AddressIncrement(address, TAG_GRANULE, accdesc);
end;
```
