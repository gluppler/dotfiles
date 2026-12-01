# LDR (literal, SIMD&FP) — Load SIMD&FP register (PC-relative literal)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldr_lit_fpsimd.html)

This instruction loads a SIMD&FP register from memory. The address that is used for the load is calculated from the PC value and an immediate offset.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

### Literal class (FEAT_FP)

| 31..30 | 29..27 | 26 | 25..24 | 23..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| opc | 011 | 1 (VR) | 00 | imm19 | Rt |

#### 32-bit encoding (opc == 00)

```asm
LDR <St>, <label>
```

#### 64-bit encoding (opc == 01)

```asm
LDR <Dt>, <label>
```

#### 128-bit encoding (opc == 10)

```asm
LDR <Qt>, <label>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
let t : integer{} = UInt(Rt);
if opc == '11' then EndOfDecode(Decode_UNDEF); end;
let size : integer{} = 4 << (UInt(opc) as integer{0..2});
let nontemporal : boolean = FALSE;
let tagchecked : boolean = FALSE;

let offset : bits(64) = SignExtend{}(imm19::'00');
```

## Assembler Symbols

- **`<St>`**: Is the 32-bit name of the SIMD&FP register to be loaded, encoded in the "Rt" field.
- **`<label>`**: Is the program label from which the data is to be loaded. Its offset from the address of this instruction, in the range +/-1MB, is encoded as "imm19" times 4.
- **`<Dt>`**: Is the 64-bit name of the SIMD&FP register to be loaded, encoded in the "Rt" field.
- **`<Qt>`**: Is the 128-bit name of the SIMD&FP register to be loaded, encoded in the "Rt" field.

## Operation

```asl
let address : bits(64) = PC64() + offset;
AArch64_CheckFPEnabled();
let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_LOAD, nontemporal,
                                                       tagchecked, privileged);
let data : bits(size*8) = Mem{size*8}(address, accdesc);
V{size*8}(t) = data;
```
