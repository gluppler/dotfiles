# AMCFGR_EL0 — Activity Monitors Configuration Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-amcfgr_el0.html)

Global configuration register for the activity monitors.

Provides information on supported features, the number of counter groups implemented, the total number of activity monitor event counters implemented, and the size of the counters. AMCFGR_EL0 is applicable to both the architected and the auxiliary counter groups.

### Configuration

AArch64 System register AMCFGR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [AMCFGR[31:0]](AArch32-amcfgr.md).

AArch64 System register AMCFGR_EL0 bits [31:0] are architecturally mapped to External register [AMCFGR[31:0]](amu.amcfgr.md) when FEAT_AMU_EXT32 is implemented.

AArch64 System register AMCFGR_EL0 bits [63:0] are architecturally mapped to External register [AMCFGR[63:0]](amu.amcfgr.md) when FEAT_AMU_EXT64 is implemented.

This register is present only when FEAT_AMUv1 is implemented. Otherwise, direct accesses to AMCFGR_EL0 are **UNDEFINED**.

### Attributes

AMCFGR_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | NCG |
| `[27:25]` | RES0 |
| `[24]` | HDBG |
| `[23:14]` | RAZ |
| `[13:8]` | SIZE |
| `[7:0]` | N |

#### Bits [63:32]

Reserved, **RES0**.

#### NCG, bits [31:28]

Defines the number of counter groups implemented, minus one.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NCG | Meaning |
| --- | --- |
| 0b0000 | One counter group implemented. |
| 0b0001 | Two counter groups implemented. |

All other values are reserved.

Access to this field is **RO**.

#### Bits [27:25]

Reserved, **RES0**.

#### HDBG, bit [24]

Halt-on-debug supported.

This feature must be supported, and so this bit is 1.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HDBG | Meaning |
| --- | --- |
| 0b0 | [AMCR_EL0](AArch64-amcr_el0.md).HDBG is **RES0**. |
| 0b1 | [AMCR_EL0](AArch64-amcr_el0.md).HDBG is read/write. |

Access to this field is **RO**.

#### Bits [23:14]

Reserved, RAZ.

#### SIZE, bits [13:8]

Defines the size of the activity monitor event counters, minus one.

The counters are 64-bit, so the value of this field is `0b111111`.

This field is used by software to determine the spacing of the counters in the memory-map. The counters are at doubleword-aligned addresses.

Reads as `0b111111`.

Access to this field is **RO**.

#### N, bits [7:0]

Defines the number of activity monitor event counters implemented in all groups.

If FEAT_AMUv1p1 is not implemented, the value of N is one less than the sum of [AMCGCR](amu.amcgcr.md).CG1NC and [AMCGCR](amu.amcgcr.md).CG0NC.

If FEAT_AMUv1p1 is implemented, then bits [15:0] of AMCG1IDR_EL0 define which auxiliary counters are implemented. The value of N is one less than the sum of [AMCGCR](amu.amcgcr.md).CG0NC and the number of auxiliary counters implemented.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AMCFGR_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b0010, op2 = 0b001)`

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
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMCFGR_EL0();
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
        X{64}(t) = AMCFGR_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMCFGR_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = AMCFGR_EL0();
end;
```
