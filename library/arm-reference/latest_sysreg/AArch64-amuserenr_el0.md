# AMUSERENR_EL0 — Activity Monitors User Enable Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-amuserenr_el0.html)

Global user enable register for the activity monitors. Enables or disables EL0 access to the activity monitors. AMUSERENR_EL0 is applicable to both the architected and the auxiliary counter groups.

### Configuration

AArch64 System register AMUSERENR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [AMUSERENR[31:0]](AArch32-amuserenr.md).

This register is present only when FEAT_AMUv1 is implemented. Otherwise, direct accesses to AMUSERENR_EL0 are **UNDEFINED**.

### Attributes

AMUSERENR_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:1]` | RES0 |
| `[0]` | EN |

#### Bits [63:1]

Reserved, **RES0**.

#### EN, bit [0]

Traps EL0 accesses to the activity monitors registers to EL1, or to EL2 when it is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, as follows:

- In AArch64 state, accesses to the following registers are trapped, reported using EC syndrome value `0x18`:
  - [AMCFGR_EL0](AArch64-amcfgr_el0.md), [AMCGCR_EL0](AArch64-amcgcr_el0.md), [AMCNTENCLR0_EL0](AArch64-amcntenclr0_el0.md), [AMCNTENCLR1_EL0](AArch64-amcntenclr1_el0.md), [AMCNTENSET0_EL0](AArch64-amcntenset0_el0.md), [AMCNTENSET1_EL0](AArch64-amcntenset1_el0.md), [AMCR_EL0](AArch64-amcr_el0.md), [AMEVCNTR0\<n\>_EL0](AArch64-amevcntr0n_el0.md), [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md), [AMEVTYPER0\<n\>_EL0](AArch64-amevtyper0n_el0.md), and [AMEVTYPER1\<n\>_EL0](AArch64-amevtyper1n_el0.md).
- In AArch32 state, MRC and MCR accesses to the following registers are trapped and reported using EC syndrome value `0x03`, MRRC and MCRR accesses are trapped and reported using EC syndrome value `0x04`:
  - [AMCFGR](AArch32-amcfgr.md), [AMCGCR](AArch32-amcgcr.md), [AMCNTENCLR0](AArch32-amcntenclr0.md), [AMCNTENCLR1](AArch32-amcntenclr1.md), [AMCNTENSET0](AArch32-amcntenset0.md), [AMCNTENSET1](AArch32-amcntenset1.md), [AMCR](AArch32-amcr.md), [AMEVCNTR0\<n\>](AArch32-amevcntr0n.md), [AMEVCNTR1\<n\>](AArch32-amevcntr1n.md), [AMEVTYPER0\<n\>](AArch32-amevtyper0n.md), and [AMEVTYPER1\<n\>](AArch32-amevtyper1n.md).

| EN | Meaning |
| --- | --- |
| 0b0 | EL0 accesses to the activity monitors registers are trapped. |
| 0b1 | This control does not cause any instructions to be trapped. Software can access all activity monitor registers at EL0. |

> - AMUSERENR_EL0 can always be read at EL0 and is not governed by this bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AMUSERENR_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b0010, op2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_AMUv1) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMUSERENR_EL0();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMUSERENR_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMUSERENR_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = AMUSERENR_EL0();
end;
```

```asm
MSR AMUSERENR_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b0010, op2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_AMUv1) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        AMUSERENR_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        AMUSERENR_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    AMUSERENR_EL0() = X{64}(t);
end;
```
