# ERXPFGF_EL1 — Selected Pseudo-fault Generation Feature Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-erxpfgf_el1.html)

Accesses [ERR\<n\>PFGF](ext-errnpfgf.md) for the error record \<n\> selected by [ERRSELR_EL1](AArch64-errselr_el1.md).SEL.

### Configuration

This register is present only when FEAT_RASv1p1 is implemented. Otherwise, direct accesses to ERXPFGF_EL1 are **UNDEFINED**.

### Attributes

ERXPFGF_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | ERRnPFGF |

#### ERRnPFGF, bits [63:0]

ERXPFGF_EL1 accesses [ERR\<n\>PFGF](ext-errnpfgf.md), where \<n\> is the value in [ERRSELR_EL1](AArch64-errselr_el1.md).SEL.

## Access Instructions

If [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is `0x0000` or [ERRSELR_EL1](AArch64-errselr_el1.md).SEL is greater than or equal to [ERRIDR_EL1](AArch64-erridr_el1.md).NUM, then one of the following occurs:

- An **UNKNOWN** error record is selected.
- ERXPFGF_EL1 is RAZ.
- Direct reads of ERXPFGF_EL1 are NOPs.
- Direct reads of ERXPFGF_EL1 are **UNDEFINED**.

If [ERRSELR_EL1](AArch64-errselr_el1.md).SEL selects an error record owned by a node that does not implement the Common Fault Injection Model Extension, then one of the following occurs:

- ERXPFGF_EL1 is RAZ.
- Direct reads of ERXPFGF_EL1 are NOPs.
- Direct reads of ERXPFGF_EL1 are **UNDEFINED**.

> A node does not implement the Common Fault Injection Model Extension if [ERR\<q\>FR](ext-errnfr.md).INJ reads as `0b00`. \<q\> is the index of the first error record owned by the same node as error record \<n\>, where \<n\> is the value in [ERRSELR_EL1](AArch64-errselr_el1.md).SEL. If the node owns a single record then q = n.

If [ERRSELR_EL1](AArch64-errselr_el1.md).SEL is not the index of the first error record owned by a node, then [ERR\<n\>PFGF](ext-errnpfgf.md) is not present, meaning reads of ERXPFGF_EL1 are **RES0**.

[ERR\<n\>PFGF](ext-errnpfgf.md) describes additional constraints that also apply when [ERR\<n\>PFGF](ext-errnpfgf.md) is accessed through ERXPFGF_EL1.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ERXPFGF_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0101, CRm = 0b0100, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_RASv1p1) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().FIEN == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().FIEN == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().ERXPFGF_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().FIEN == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ERRPFGF(UInt(ERRSELR_EL1().SEL));
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().FIEN == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ERRPFGF(UInt(ERRSELR_EL1().SEL));
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ERRPFGF(UInt(ERRSELR_EL1().SEL));
end;
```
