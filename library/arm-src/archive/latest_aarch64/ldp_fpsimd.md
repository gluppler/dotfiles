# LDP (SIMD&FP) — Load pair of SIMD&FP registers

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldp_fpsimd.html)

This instruction loads a pair of SIMD&FP registers from memory. The address that is used for the load is calculated from a base register value and an optional immediate offset.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 3 classes: Post-index , Pre-index and Signed offset

### Post-index class (FEAT_FP)

| 31..30 | 29..27 | 26 | 25..23 | 22 | 21..15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| opc | 101 | 1 (VR) | 001 | 1 (L) | imm7 | Rt2 | Rn | Rt |

#### 32-bit encoding (opc == 00)

```asm
LDP <St1>, <St2>, [<Xn|SP>], #<imm>
```

#### 64-bit encoding (opc == 01)

```asm
LDP <Dt1>, <Dt2>, [<Xn|SP>], #<imm>
```

#### 128-bit encoding (opc == 10)

```asm
LDP <Qt1>, <Qt2>, [<Xn|SP>], #<imm>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;

let wback : boolean = TRUE;
let postindex : boolean = TRUE;
```

### Pre-index class (FEAT_FP)

| 31..30 | 29..27 | 26 | 25..23 | 22 | 21..15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| opc | 101 | 1 (VR) | 011 | 1 (L) | imm7 | Rt2 | Rn | Rt |

#### 32-bit encoding (opc == 00)

```asm
LDP <St1>, <St2>, [<Xn|SP>, #<imm>]!
```

#### 64-bit encoding (opc == 01)

```asm
LDP <Dt1>, <Dt2>, [<Xn|SP>, #<imm>]!
```

#### 128-bit encoding (opc == 10)

```asm
LDP <Qt1>, <Qt2>, [<Xn|SP>, #<imm>]!
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;

let wback : boolean = TRUE;
let postindex : boolean = FALSE;
```

### Signed offset class (FEAT_FP)

| 31..30 | 29..27 | 26 | 25..23 | 22 | 21..15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| opc | 101 | 1 (VR) | 010 | 1 (L) | imm7 | Rt2 | Rn | Rt |

#### 32-bit encoding (opc == 00)

```asm
LDP <St1>, <St2>, [<Xn|SP>{, #<imm>}]
```

#### 64-bit encoding (opc == 01)

```asm
LDP <Dt1>, <Dt2>, [<Xn|SP>{, #<imm>}]
```

#### 128-bit encoding (opc == 10)

```asm
LDP <Qt1>, <Qt2>, [<Xn|SP>{, #<imm>}]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;

let wback : boolean = FALSE;
let postindex : boolean = FALSE;
```

For information about the **CONSTRAINED UNPREDICTABLE** behavior of this instruction, see *Architectural Constraints on UNPREDICTABLE behaviors*, and particularly *LDP (SIMD&FP)*.

## Assembler Symbols

- **`<St1>`**: Is the 32-bit name of the first SIMD&FP register to be transferred, encoded in the "Rt" field.
- **`<St2>`**: Is the 32-bit name of the second SIMD&FP register to be transferred, encoded in the "Rt2" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<imm>`**: For the "Post-index 32-bit" and "Pre-index 32-bit" variants: is the signed immediate byte offset, a multiple of 4 in the range -256 to 252, encoded in the "imm7" field as \<imm\>/4.
- **`<imm>`**: For the "Post-index 64-bit" and "Pre-index 64-bit" variants: is the signed immediate byte offset, a multiple of 8 in the range -512 to 504, encoded in the "imm7" field as \<imm\>/8.
- **`<imm>`**: For the "Post-index 128-bit" and "Pre-index 128-bit" variants: is the signed immediate byte offset, a multiple of 16 in the range -1024 to 1008, encoded in the "imm7" field as \<imm\>/16.
- **`<imm>`**: For the "Signed offset 32-bit" variant: is the optional signed immediate byte offset, a multiple of 4 in the range -256 to 252, defaulting to 0 and encoded in the "imm7" field as \<imm\>/4.
- **`<imm>`**: For the "Signed offset 64-bit" variant: is the optional signed immediate byte offset, a multiple of 8 in the range -512 to 504, defaulting to 0 and encoded in the "imm7" field as \<imm\>/8.
- **`<imm>`**: For the "Signed offset 128-bit" variant: is the optional signed immediate byte offset, a multiple of 16 in the range -1024 to 1008, defaulting to 0 and encoded in the "imm7" field as \<imm\>/16.
- **`<Dt1>`**: Is the 64-bit name of the first SIMD&FP register to be transferred, encoded in the "Rt" field.
- **`<Dt2>`**: Is the 64-bit name of the second SIMD&FP register to be transferred, encoded in the "Rt2" field.
- **`<Qt1>`**: Is the 128-bit name of the first SIMD&FP register to be transferred, encoded in the "Rt" field.
- **`<Qt2>`**: Is the 128-bit name of the second SIMD&FP register to be transferred, encoded in the "Rt2" field.

## Shared Decode

```asl
let t : integer{} = UInt(Rt);
let t2 : integer{} = UInt(Rt2);
let n : integer{} = UInt(Rn);
let nontemporal : boolean = FALSE;
let scale : integer{} = 2 + (UInt(opc) as integer{0..2});
let datasize : integer{} = 8 << scale;
let offset : bits(64) = LSL(SignExtend{64}(imm7), scale);
let tagchecked : boolean = wback || n != 31;

var rt_unknown : boolean = FALSE;
if t == t2 then
    let c : Constraint = ConstrainUnpredictable(Unpredictable_LDPOVERLAP);
    assert c IN {Constraint_UNKNOWN, Constraint_UNDEF, Constraint_NOP};
    case c of
        when Constraint_UNKNOWN =>    rt_unknown = TRUE;    // Result is UNKNOWN
        when Constraint_UNDEF =>      EndOfDecode(Decode_UNDEF);
        when Constraint_NOP =>        EndOfDecode(Decode_NOP);
    end;
end;
```

## Operation

```asl
AArch64_CheckFPEnabled();
var address : bits(64);

let privileged : boolean = PSTATE.EL != EL0;
let ispair : boolean = TRUE;
let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_LOAD, nontemporal,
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

let data : bits(2*datasize) = Mem{2*datasize}(address, accdesc);
if rt_unknown then
    V{datasize}(t) = ARBITRARY : bits(datasize);
elsif BigEndian(accdesc.acctype) then
    V{datasize}(t2) = data[(datasize-1):0];
    V{datasize}(t)  = data[(2*datasize-1):datasize];
else
    V{datasize}(t)  = data[(datasize-1):0];
    V{datasize}(t2) = data[(2*datasize-1):datasize];
end;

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
