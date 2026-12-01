# TLBTR — TLB Type Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-tlbtr.html)

Provides information about the TLB implementation. The register must define whether the implementation provides separate instruction and data TLBs, or a unified TLB. Normally, the **IMPLEMENTATION DEFINED** information in this register includes the number of lockable entries in the TLB.

### Configuration

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to TLBTR are **UNDEFINED**.

### Attributes

TLBTR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | IMPLEMENTATION DEFINED |
| `[0]` | nU |

#### IMPLEMENTATION DEFINED, bits [31:1]

**IMPLEMENTATION DEFINED**.

#### nU, bit [0]

Not Unified TLB. Indicates whether the implementation has a unified TLB.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| nU | Meaning |
| --- | --- |
| 0b0 | Unified TLB. |
| 0b1 | Separate Instruction and Data TLBs. |

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0000, opc2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = TLBTR();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = TLBTR();
elsif PSTATE.EL == EL3 then
    R(t) = TLBTR();
end;
```
