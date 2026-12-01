# ICH_AP1R<n>_EL2, n = 0 - 3 — Interrupt Controller Hyp Active Priorities Group 1 Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_ap1rn_el2.html)

Provides information about Group 1 virtual active priorities for EL2.

### Configuration

AArch64 System register ICH_AP1R\<n\>_EL2 bits [31:0] are architecturally mapped to AArch32 System register [ICH_AP1R\<n\>[31:0]](AArch32-ich_ap1rn.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented), (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_AP1R\<n\>_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

When FEAT_GCIE_LEGACY is implemented, AArch64 System register ICH_AP1R0_EL2 bits [31:0] are architecturally mapped to AArch64 System register ICH_APR_EL2[31:0].

### Attributes

ICH_AP1R\<n\>_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | NMI |
| `[62:32]` | RES0 |
| `[31]` | P31 |
| `[30]` | P30 |
| `[29]` | P29 |
| `[28]` | P28 |
| `[27]` | P27 |
| `[26]` | P26 |
| `[25]` | P25 |
| `[24]` | P24 |
| `[23]` | P23 |
| `[22]` | P22 |
| `[21]` | P21 |
| `[20]` | P20 |
| `[19]` | P19 |
| `[18]` | P18 |
| `[17]` | P17 |
| `[16]` | P16 |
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

#### NMI, bit [63] when (FEAT_GICv3_NMI is implemented or FEAT_GCIE_LEGACY is implemented) and n == 0

Indicates whether the running virtual priority is from a NMI.

| NMI | Meaning |
| --- | --- |
| 0b0 | There is no active Group 1 NMI, or all active Group 1 NMIs have undergone priority drop. |
| 0b1 | There is an active Group 1 NMI. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bits [62:32]

Reserved, **RES0**.

#### P<x>, bit [x], for x = 31 to 0

Group 1 interrupt active priorities. Possible values of each bit are:

| P\<x\> | Meaning |
| --- | --- |
| 0b0 | There is no Group 1 interrupt active with this priority level, or all active Group 1 interrupts with this priority level have undergone priority-drop. |
| 0b1 | There is a Group 1 interrupt active with this priority level which has not undergone priority drop. |

The correspondence between priority levels and bits depends on the number of bits of priority that are implemented.

If 5 bits of preemption are implemented (bits [7:3] of priority), then there are 32 preemption levels, and the active state of these preemption levels are held in ICH_AP1R0_EL2 in the bits corresponding to Priority[7:3].

If 6 bits of preemption are implemented (bits [7:2] of priority), then there are 64 preemption levels, and:

- The active state of preemption levels 0 - 124 are held in ICH_AP1R0_EL2 in the bits corresponding to 0:Priority[6:2].
- The active state of preemption levels 128 - 252 are held in ICH_AP1R1_EL2 in the bits corresponding to 1:Priority[6:2].

If 7 bits of preemption are implemented (bits [7:1] of priority), then there are 128 preemption levels, and:

- The active state of preemption levels 0 - 62 are held in ICH_AP1R0_EL2 in the bits corresponding to 00:Priority[5:1].
- The active state of preemption levels 64 - 126 are held in ICH_AP1R1_EL2 in the bits corresponding to 01:Priority[5:1].
- The active state of preemption levels 128 - 190 are held in ICH_AP1R2_EL2 in the bits corresponding to 10:Priority[5:1].
- The active state of preemption levels 192 - 254 are held in ICH_AP1R3_EL2 in the bits corresponding to 11:Priority[5:1].

> Having the bit corresponding to a priority set to 1 in both [ICH_AP0R\<n\>_EL2](AArch64-ich_ap0rn_el2.md) and ICH_AP1R\<n\>_EL2 might result in **UNPREDICTABLE** behavior of the interrupt prioritization system for virtual interrupts.

The reset behavior of this field is:

- On a Warm reset, this field resets to the expression `0x00000000`.

#### Additional information

If FEAT_GICv3 is implemented, this register is always used for legacy VMs, regardless of the group of the virtual interrupt. Reads and writes to [GICV_APR\<n\>](ext-gicv_aprn.md) access [ICH_AP1R\<n\>_EL2](AArch64-ich_ap1rn_el2.md). For more information about support for legacy VMs, see 'Support for legacy operation of VMs' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

## Access Instructions

If FEAT_GCIE_LEGACY is implemented, only 32 priority levels are supported, which means that ICH_AP1R0_EL2 is the only implemented register.

ICH_AP1R1_EL2 is implemented only in implementations that support 6 or more bits of preemption. ICH_AP1R2_EL2 and ICH_AP1R3_EL2 are implemented only in implementations that support 7 bits of preemption. Unimplemented registers are **UNDEFINED**.

> The number of bits of preemption is indicated by [ICH_VTR_EL2](AArch64-ich_vtr_el2.md).PREbits

Writing to these registers with any value other than the last read value of the register (or `0x00000000` for a newly set up virtual machine) can result in **UNPREDICTABLE** behavior of the virtual interrupt prioritization system allowing either:

- Virtual interrupts that should preempt execution to not preempt execution.
- Interrupts that should not preempt execution to preempt execution at EL1 or EL0.

Writing to the active priority registers in any order other than the following order will result in **UNPREDICTABLE** behavior:

- [ICH_AP0R\<n\>_EL2](AArch64-ich_ap0rn_el2.md).
- [ICH_AP1R\<n\>_EL2](AArch64-ich_ap1rn_el2.md).

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_AP1R<m>_EL2 ; Where m = 0-3
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1001, op2 = 0b0:m[1:0])`

```asl
let m:integer = UInt(op2[1:0]);

if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif m == 1 && NUM_GIC_PREEMPTION_BITS < 6 then
    Undefined();
elsif (m == 2 || m == 3) && NUM_GIC_PREEMPTION_BITS < 7 then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        X{64}(t) = NVMem(0x4A0 + (8 * m));
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = ICH_AP1R_EL2(m);
    end;
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = ICH_AP1R_EL2(m);
    end;
end;
```

```asm
MSR ICH_AP1R<m>_EL2, <Xt> ; Where m = 0-3
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1001, op2 = 0b0:m[1:0])`

```asl
let m:integer = UInt(op2[1:0]);

if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif m == 1 && NUM_GIC_PREEMPTION_BITS < 6 then
    Undefined();
elsif (m == 2 || m == 3) && NUM_GIC_PREEMPTION_BITS < 7 then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        NVMem(0x4A0 + (8 * m)) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        ICH_AP1R_EL2(m) = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        ICH_AP1R_EL2(m) = X{64}(t);
    end;
end;
```
