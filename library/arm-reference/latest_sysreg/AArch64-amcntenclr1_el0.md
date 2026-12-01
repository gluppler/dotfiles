# AMCNTENCLR1_EL0 — Activity Monitors Count Enable Clear Register 1

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-amcntenclr1_el0.html)

Disable control bits for the auxiliary activity monitors event counters, [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md).

### Configuration

AArch64 System register AMCNTENCLR1_EL0 bits [31:0] are architecturally mapped to AArch32 System register [AMCNTENCLR1[31:0]](AArch32-amcntenclr1.md).

AArch64 System register AMCNTENCLR1_EL0 bits [31:0] are architecturally mapped to External register [AMCNTENCLR1[31:0]](amu.amcntenclr1.md).

AArch64 System register AMCNTENCLR1_EL0 bits [31:0] are architecturally mapped to External register [AMCNTENSET1[31:0]](amu.amcntenset1.md).

AArch64 System register AMCNTENCLR1_EL0 bits [31:0] are architecturally mapped to External register [AMCNTENCLR[63:32]](amu.amcntenclr.md).

This register is present only when FEAT_AMUv1 is implemented. Otherwise, direct accesses to AMCNTENCLR1_EL0 are **UNDEFINED**.

### Attributes

AMCNTENCLR1_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15]` | P15 |
| `[14]` | P14 |
| `[13]` | P13 |
| `[12]` | P12 |
| `[11]` | P11 |
| `[10]` | P10 |
| `[9]` | P9 |
| `[8]` | P8 |
| `[7]` | P7 |
| `[6]` | P6 |
| `[5]` | P5 |
| `[4]` | P4 |
| `[3]` | P3 |
| `[2]` | P2 |
| `[1]` | P1 |
| `[0]` | P0 |

#### Bits [63:16]

Reserved, **RES0**.

#### P<n>, bit [n], for n = 15 to 0

Activity monitor event counter disable bit for [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md).

Possible values of each bit are:

| P\<n\> | Meaning |
| --- | --- |
| 0b0 | When read, means that [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) is disabled. When written, has no effect. |
| 0b1 | When read, means that [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) is enabled. When written, disables [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md). |

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x00000000`.

Accessing this field has the following behavior:

- When n >= UInt(AMCGCR_EL0.CG1NC), access to this field is **RAZ/WI**.
- When auxiliary activity monitor event counter \<n\> is not implemented, access to this field is **RAZ/WI**.
- Otherwise, access to this field is **W1C**.

## Access Instructions

If there are no auxiliary monitor event counters implemented, reads and writes of AMCNTENCLR1_EL0 are **UNDEFINED**.

> There are no implemented auxiliary activity monitor event counters when [AMCFGR_EL0](AArch64-amcfgr_el0.md).NCG == `0b0000`.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AMCNTENCLR1_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b0011, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AMUv1) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if AMUSERENR_EL0().EN == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HAFGRTR_EL2().AMCNTEN1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMCNTENCLR1_EL0();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HAFGRTR_EL2().AMCNTEN1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMCNTENCLR1_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMCNTENCLR1_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = AMCNTENCLR1_EL0();
end;
```

```asm
MSR AMCNTENCLR1_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b0011, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AMUv1) then
    Undefined();
elsif IsHighestEL(PSTATE.EL) then
    Write_AMCNTENCLR1_EL0(X{64}(t));
else
    Undefined();
end;
```
