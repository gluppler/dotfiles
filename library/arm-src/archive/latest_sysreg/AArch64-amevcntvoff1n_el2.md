# AMEVCNTVOFF1<n>_EL2, n = 0 - 15 — Activity Monitors Event Counter Virtual Offset Registers 1

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-amevcntvoff1n_el2.html)

Holds the 64-bit virtual offset for auxiliary activity monitor events.

### Configuration

This register is present only when FEAT_AMUv1p1 is implemented and the virtual offset for auxiliary activity monitor event counter \<n\> is implemented. Otherwise, direct accesses to AMEVCNTVOFF1\<n\>_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

AMEVCNTVOFF1\<n\>_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | VOffset |

#### VOffset, bits [63:0]

Virtual offset.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

If the virtual offset for auxiliary activity monitor event counter \<n\> is not implemented, then reads and writes of AMEVCNTVOFF1\<n\>_EL2 are **UNDEFINED**.

> [AMCG1IDR_EL0](AArch64-amcg1idr_el0.md) identifies which auxiliary activity monitor event counters have a corresponding virtual offset implemented.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AMEVCNTVOFF1<n>_EL2 ; Where n = 0-15
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1101, CRm = 0b101:n[3], op2 = n[2:0])`

```asl
let n:integer = UInt(CRm[0] :: op2[2:0]);

if !(IsFeatureImplemented(FEAT_AMUv1p1) && IsG1ActivityMonitorOffsetImplemented(n)) then
    Undefined();
elsif n >= NUM_AMU_CG1_MONITORS then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().AMVOFFEN == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0xA80 + (8 * n));
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().AMVOFFEN == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMEVCNTVOFF1_EL2(n);
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = AMEVCNTVOFF1_EL2(n);
end;
```

```asm
MSR AMEVCNTVOFF1<n>_EL2, <Xt> ; Where n = 0-15
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1101, CRm = 0b101:n[3], op2 = n[2:0])`

```asl
let n:integer = UInt(CRm[0] :: op2[2:0]);

if !(IsFeatureImplemented(FEAT_AMUv1p1) && IsG1ActivityMonitorOffsetImplemented(n)) then
    Undefined();
elsif n >= NUM_AMU_CG1_MONITORS then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().AMVOFFEN == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0xA80 + (8 * n)) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().AMVOFFEN == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        AMEVCNTVOFF1_EL2(n) = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    AMEVCNTVOFF1_EL2(n) = X{64}(t);
end;
```
