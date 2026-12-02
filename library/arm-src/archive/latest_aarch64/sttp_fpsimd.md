# STTP (SIMD&FP) — Store unprivileged pair of SIMD&FP registers

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sttp_fpsimd.html)

This instruction stores a pair of SIMD&FP registers to memory. The address used for the store is calculated from a base register value and an immediate offset.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

Explicit Memory effects produced by the instruction behave as if the instruction was executed at EL0 if the *Effective value* of PSTATE.UAO is 0 and either:

- The instruction is executed at EL1.
- The instruction is executed at EL2 when the *Effective value* of *HCR_EL2()*.{E2H, TGE} is '11'.

Otherwise, the Explicit Memory effects operate with the restrictions determined by the Exception level at which the instruction is executed.

It has encodings from 3 classes: Post-index , Pre-index and Signed offset

### Post-index class (FEAT_FP && FEAT_LSUI)

| 31..30 | 29..28 | 27 | 26 | 25 | 24..23 | 22 | 21..15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11 (opc) | 10 | 1 | 1 (VR) | 0 | 01 | 0 (L) | imm7 | Rt2 | Rn | Rt |

#### Encoding

```asm
STTP <Qt1>, <Qt2>, [<Xn|SP>], #<imm>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_FP) || !IsFeatureImplemented(FEAT_LSUI) then
    EndOfDecode(Decode_UNDEF);
end;

let wback : boolean = TRUE;
let postindex : boolean = TRUE;
```

### Pre-index class (FEAT_FP && FEAT_LSUI)

| 31..30 | 29..28 | 27 | 26 | 25 | 24..23 | 22 | 21..15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11 (opc) | 10 | 1 | 1 (VR) | 0 | 11 | 0 (L) | imm7 | Rt2 | Rn | Rt |

#### Encoding

```asm
STTP <Qt1>, <Qt2>, [<Xn|SP>, #<imm>]!
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_FP) || !IsFeatureImplemented(FEAT_LSUI) then
    EndOfDecode(Decode_UNDEF);
end;

let wback : boolean = TRUE;
let postindex : boolean = FALSE;
```

### Signed offset class (FEAT_FP && FEAT_LSUI)

| 31..30 | 29..28 | 27 | 26 | 25 | 24..23 | 22 | 21..15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11 (opc) | 10 | 1 | 1 (VR) | 0 | 10 | 0 (L) | imm7 | Rt2 | Rn | Rt |

#### Encoding

```asm
STTP <Qt1>, <Qt2>, [<Xn|SP>{, #<imm>}]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_FP) || !IsFeatureImplemented(FEAT_LSUI) then
    EndOfDecode(Decode_UNDEF);
end;

let wback : boolean = FALSE;
let postindex : boolean = FALSE;
```

## Assembler Symbols

- **`<Qt1>`**: Is the 128-bit name of the first SIMD&FP register to be transferred, encoded in the "Rt" field.
- **`<Qt2>`**: Is the 128-bit name of the second SIMD&FP register to be transferred, encoded in the "Rt2" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<imm>`**: For the "Post-index" and "Pre-index" variants: is the signed immediate byte offset, a multiple of 16 in the range -1024 to 1008, encoded in the "imm7" field as \<imm\>/16.
- **`<imm>`**: For the "Signed offset" variant: is the optional signed immediate byte offset, a multiple of 16 in the range -1024 to 1008, defaulting to 0 and encoded in the "imm7" field as \<imm\>/16.

## Shared Decode

```asl
let t : integer{} = UInt(Rt);
let t2 : integer{} = UInt(Rt2);
let n : integer{} = UInt(Rn);
let nontemporal : boolean = FALSE;
let datasize : integer{} = 128;
let offset : bits(64) = LSL(SignExtend{64}(imm7), 4);
let tagchecked : boolean = wback || n != 31;
```

## Operation

```asl
AArch64_CheckFPEnabled();
var address : bits(64);

let privileged : boolean = AArch64_IsUnprivAccessPriv();
let ispair : boolean = TRUE;
let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_STORE, nontemporal,
                                                    tagchecked, privileged, ispair);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

if !postindex then
    address = AddressAdd(address, offset, accdesc);
end;

var data : bits(2*datasize);
if BigEndian(accdesc.acctype) then
    data = V{datasize}(t) :: V{datasize}(t2);
else
    data = V{datasize}(t2) :: V{datasize}(t);
end;

Mem{2*datasize}(address, accdesc) = data;

if wback then
    if postindex then
        address = AddressAdd(address, offset, accdesc);
    end;
    if n == 31 then
        SP{64}() = address;
    else
        X{64}(n) = address;
    end;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
