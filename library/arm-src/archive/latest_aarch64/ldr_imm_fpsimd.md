# LDR (immediate, SIMD&FP) — Load SIMD&FP register (immediate offset)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldr_imm_fpsimd.html)

This instruction loads an element from memory, and writes the result as a scalar to the SIMD&FP register. The address that is used for the load is calculated from a base register value, a signed immediate offset, and an optional offset that is a multiple of the element size.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 3 classes: Post-index , Pre-index and Unsigned offset

### Post-index class (FEAT_FP)

| 31..30 | 29..27 | 26 | 25..24 | 23..22 | 21 | 20..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| size | 111 | 1 (VR) | 00 | x1 (opc) | 0 | imm9 | 01 | Rn | Rt |

#### 8-bit encoding (size == 00 && opc == 01)

```asm
LDR <Bt>, [<Xn|SP>], #<simm>
```

#### 16-bit encoding (size == 01 && opc == 01)

```asm
LDR <Ht>, [<Xn|SP>], #<simm>
```

#### 32-bit encoding (size == 10 && opc == 01)

```asm
LDR <St>, [<Xn|SP>], #<simm>
```

#### 64-bit encoding (size == 11 && opc == 01)

```asm
LDR <Dt>, [<Xn|SP>], #<simm>
```

#### 128-bit encoding (size == 00 && opc == 11)

```asm
LDR <Qt>, [<Xn|SP>], #<simm>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
if opc[1] == '1' && size != '00' then EndOfDecode(Decode_UNDEF); end;
let scale : integer{} = if opc[1] == '1' then 4 else UInt(size);
let wback : boolean = TRUE;
let postindex : boolean = TRUE;
let offset : bits(64) = SignExtend{}(imm9);
```

### Pre-index class (FEAT_FP)

| 31..30 | 29..27 | 26 | 25..24 | 23..22 | 21 | 20..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| size | 111 | 1 (VR) | 00 | x1 (opc) | 0 | imm9 | 11 | Rn | Rt |

#### 8-bit encoding (size == 00 && opc == 01)

```asm
LDR <Bt>, [<Xn|SP>, #<simm>]!
```

#### 16-bit encoding (size == 01 && opc == 01)

```asm
LDR <Ht>, [<Xn|SP>, #<simm>]!
```

#### 32-bit encoding (size == 10 && opc == 01)

```asm
LDR <St>, [<Xn|SP>, #<simm>]!
```

#### 64-bit encoding (size == 11 && opc == 01)

```asm
LDR <Dt>, [<Xn|SP>, #<simm>]!
```

#### 128-bit encoding (size == 00 && opc == 11)

```asm
LDR <Qt>, [<Xn|SP>, #<simm>]!
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
if opc[1] == '1' && size != '00' then EndOfDecode(Decode_UNDEF); end;
let scale : integer{} = if opc[1] == '1' then 4 else UInt(size);
let wback : boolean = TRUE;
let postindex : boolean = FALSE;
let offset : bits(64) = SignExtend{}(imm9);
```

### Unsigned offset class (FEAT_FP)

| 31..30 | 29..27 | 26 | 25..24 | 23..22 | 21..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| size | 111 | 1 (VR) | 01 | x1 (opc) | imm12 | Rn | Rt |

#### 8-bit encoding (size == 00 && opc == 01)

```asm
LDR <Bt>, [<Xn|SP>{, #<pimm>}]
```

#### 16-bit encoding (size == 01 && opc == 01)

```asm
LDR <Ht>, [<Xn|SP>{, #<pimm>}]
```

#### 32-bit encoding (size == 10 && opc == 01)

```asm
LDR <St>, [<Xn|SP>{, #<pimm>}]
```

#### 64-bit encoding (size == 11 && opc == 01)

```asm
LDR <Dt>, [<Xn|SP>{, #<pimm>}]
```

#### 128-bit encoding (size == 00 && opc == 11)

```asm
LDR <Qt>, [<Xn|SP>{, #<pimm>}]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
if opc[1] == '1' && size != '00' then EndOfDecode(Decode_UNDEF); end;
let scale : integer{} = if opc[1] == '1' then 4 else UInt(size);
let wback : boolean = FALSE;
let postindex : boolean = FALSE;
let offset : bits(64) = LSL(ZeroExtend{64}(imm12), scale);
```

## Assembler Symbols

- **`<Bt>`**: Is the 8-bit name of the SIMD&FP register to be transferred, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<simm>`**: Is the signed immediate byte offset, in the range -256 to 255, encoded in the "imm9" field.
- **`<Ht>`**: Is the 16-bit name of the SIMD&FP register to be transferred, encoded in the "Rt" field.
- **`<St>`**: Is the 32-bit name of the SIMD&FP register to be transferred, encoded in the "Rt" field.
- **`<Dt>`**: Is the 64-bit name of the SIMD&FP register to be transferred, encoded in the "Rt" field.
- **`<Qt>`**: Is the 128-bit name of the SIMD&FP register to be transferred, encoded in the "Rt" field.
- **`<pimm>`**: For the "8-bit" variant: is the optional positive immediate byte offset, in the range 0 to 4095, defaulting to 0 and encoded in the "imm12" field.
- **`<pimm>`**: For the "16-bit" variant: is the optional positive immediate byte offset, a multiple of 2 in the range 0 to 8190, defaulting to 0 and encoded in the "imm12" field as \<pimm\>/2.
- **`<pimm>`**: For the "32-bit" variant: is the optional positive immediate byte offset, a multiple of 4 in the range 0 to 16380, defaulting to 0 and encoded in the "imm12" field as \<pimm\>/4.
- **`<pimm>`**: For the "64-bit" variant: is the optional positive immediate byte offset, a multiple of 8 in the range 0 to 32760, defaulting to 0 and encoded in the "imm12" field as \<pimm\>/8.
- **`<pimm>`**: For the "128-bit" variant: is the optional positive immediate byte offset, a multiple of 16 in the range 0 to 65520, defaulting to 0 and encoded in the "imm12" field as \<pimm\>/16.

## Shared Decode

```asl
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);
let datasize : integer{} = 8 << scale;
let nontemporal : boolean = FALSE;
let tagchecked : boolean = wback || n != 31;
```

## Operation

```asl
AArch64_CheckFPEnabled();
var address : bits(64);

let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_LOAD, nontemporal, tagchecked,
                                                    privileged);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

if !postindex then
    address = AddressAdd(address, offset, accdesc);
end;

V{datasize}(t) = Mem{datasize}(address, accdesc);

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
