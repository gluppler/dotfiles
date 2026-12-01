# PMBLIMITR_EL1 — Profiling Buffer Limit Address Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmblimitr_el1.html)

Defines the upper limit for the profiling buffer, and enables the profiling buffer

### Configuration

This register is present only when FEAT_SPE is implemented. Otherwise, direct accesses to PMBLIMITR_EL1 are **UNDEFINED**.

### Attributes

PMBLIMITR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:12]` | LIMIT |
| `[11:8]` | RES0 |
| `[7]` | nVM |
| `[6]` | RES0 |
| `[5]` | PMFZ |
| `[4:3]` | RES0 |
| `[2:1]` | FM |
| `[0]` | E |

#### LIMIT, bits [63:12]

Limit address. PMBLIMITR_EL1.LIMIT:Zeros(12) is the address of the first byte in memory after the last byte in the profiling buffer. If the smallest implemented translation granule is not 4KB, then bits[N-1:12] are **RES0**, where N is the **IMPLEMENTATION DEFINED** value, Log<sub>2</sub>(smallest implemented translation granule).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [11:8]

Reserved, **RES0**.

#### nVM, bit [7] when FEAT_SPE_nVM is implemented

Address mode.

| nVM | Meaning |
| --- | --- |
| 0b0 | The Profiling Buffer pointers are virtual addresses. |
| 0b1 | The Profiling Buffer pointers are:<br>• Physical address in the owning security state if the owning translation regime has no stage 2 translation.<br>• Intermediate physical addresses in the owning security state if the owning translation regime has stage 2 translations. |

If the Effective value of [PMSCR_EL2](AArch64-pmscr_el2.md).EnVM is 0, then the PE ignores the value of this field, and the Profiling Buffer pointers are always virtual addresses.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### Bit [6]

Reserved, **RES0**.

#### PMFZ, bit [5] when FEAT_SPEv1p2 is implemented

Freeze PMU on SPE event. Stop PMU event counters when [PMBSR_EL1](AArch64-pmbsr_el1.md).S == 1.

| PMFZ | Meaning |
| --- | --- |
| 0b0 | Do not freeze PMU event counters on Statistical Profiling Buffer Management event. |
| 0b1 | Freeze PMU event counters on Statistical Profiling Buffer Management event. |

The PMU event counters affected by this control is controlled by [PMCR_EL0](AArch64-pmcr_el0.md).FZS and, if EL2 is implemented, [MDCR_EL2](AArch64-mdcr_el2.md).HPMFZS. See the descriptions of these control bits for more information.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [4:3]

Reserved, **RES0**.

#### FM, bits [2:1]

Fill mode.

| FM | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | Fill mode. Stop collection and raise maintenance interrupt on buffer fill. |  |
| 0b10 | Discard mode. All output is discarded. | When FEAT_SPEv1p2 is implemented |

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### E, bit [0]

Profiling Buffer enable

| E | Meaning |
| --- | --- |
| 0b0 | All output is discarded. |
| 0b1 | Profiling buffer enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMBLIMITR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1010, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_SPE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMBLIMITR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().E2PB IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x800);
    else
        X{64}(t) = PMBLIMITR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMBLIMITR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMBLIMITR_EL1();
end;
```

```asm
MSR PMBLIMITR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1010, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_SPE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMBLIMITR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().E2PB IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x800) = X{64}(t);
    else
        PMBLIMITR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMBLIMITR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PMBLIMITR_EL1() = X{64}(t);
end;
```
