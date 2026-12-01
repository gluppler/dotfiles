# HSTR_EL2 — Hypervisor System Trap Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hstr_el2.html)

Controls trapping to EL2 of EL1 or lower AArch32 accesses to the System register in the coproc == `0b1111` encoding space, by the CRn value used to access the register using MCR or MRC instruction. When the register is accessible using an MCRR or MRRC instruction, this is the CRm value used to access the register.

### Configuration

AArch64 System register HSTR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [HSTR[31:0]](AArch32-hstr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to HSTR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

HSTR_EL2 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15]` | T15 |
| `[14]` | RES0 |
| `[13]` | T13 |
| `[12]` | T12 |
| `[11]` | T11 |
| `[10]` | T10 |
| `[9]` | T9 |
| `[8]` | T8 |
| `[7]` | T7 |
| `[6]` | T6 |
| `[5]` | T5 |
| `[4]` | RES0 |
| `[3]` | T3 |
| `[2]` | T2 |
| `[1]` | T1 |
| `[0]` | T0 |

#### Bits [63:16]

Reserved, **RES0**.

#### T<n>, bit [n], for n = 15, 13 to 5, 3 to 0

The remaining fields control whether EL0 and EL1 accesses, using MCR, MRC, MCRR, and MRRC instructions, to the System registers in the coproc == `0b1111` encoding space, are trapped to EL2 as follows:

- MCR or MRC accesses to these registers that are trapped to EL2 are reported using EC syndrome value `0x03`, unless the access is **UNDEFINED**.
- MCRR or MRRC accesses to these registers that are trapped to EL2 are reported using EC syndrome value `0x04`, unless the access is **UNDEFINED**.

| T\<n\> | Meaning |
| --- | --- |
| 0b0 | This control has no effect on EL0 or EL1 accesses to System registers. |
| 0b1 | System registers in the coproc == `0b1111` encoding space and CRn == \<n\> or CRm == \<n\> where T\<n\> is the name of this field, are trapped as follows:<br>• An EL1 MCR or MRC access is trapped to EL2.<br>• An EL0 MCR or MRC access is trapped to EL2, if the access is not **UNDEFINED** when the value of this field is 0.<br>• An EL1 MCRR or MRRC access is trapped to EL2.<br>• An EL0 MCRR or MRRC access is trapped to EL2, if the access is not **UNDEFINED** when the value of this field is 0.<br>It is **IMPLEMENTATION DEFINED** whether an EL0 access using AArch32 is trapped to EL2, or is **UNDEFINED**.<br>If the access is **UNDEFINED**, and generates an exception that is taken to EL1 or EL2 using AArch64, this is reported with EC syndrome value `0x00`.<br>Arm expects that trapping to EL2 of EL0 accesses to these registers is unusual and used only when the hypervisor must virtualize EL0 operation. Arm recommends that, whenever possible, EL0 accesses to these registers behave as they would if the implementation did not include EL2. This means that, if the architecture does not support the EL0 access, then the register access instruction is treated as **UNDEFINED** and generates an exception that is taken to EL1. |

For example, when HSTR_EL2.T7 is 1, for instructions executed at EL1:

- An MCR or MRC instruction with coproc set to `0b1111` and \<CRn\> set to c7 is trapped to EL2.
- An MCRR or MRRC instruction with coproc set to `0b1111` and \<CRm\> set to c7 is trapped to EL2.

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this field behaves as 0 for all purposes other than a direct read of the value of this bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [14, 4]

Reserved, **RES0**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | RES0 |

#### Bits [63:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HSTR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0001, op2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x080);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = HSTR_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = HSTR_EL2();
end;
```

```asm
MSR HSTR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0001, op2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x080) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    HSTR_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    HSTR_EL2() = X{64}(t);
end;
```
