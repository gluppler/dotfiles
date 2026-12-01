# NMRR — Normal Memory Remap Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-nmrr.html)

Provides additional mapping controls for memory regions that are mapped as Normal memory by their entry in the [PRRR](AArch32-prrr.md).

Used in conjunction with the [PRRR](AArch32-prrr.md).

### Configuration

This register is banked between NMRR and NMRR_S and NMRR_NS.

AArch32 System register NMRR bits [31:0] are architecturally mapped to AArch64 System register [MAIR_EL1[63:32]](AArch64-mair_el1.md) when (EL3 is not implemented or EL3 is using AArch64) and TTBCR.EAE == '0'.

AArch32 System register NMRR bits [31:0] are architecturally mapped to AArch32 System register [MAIR1[31:0]](AArch32-mair1.md) when EL3 is not implemented or EL3 is using AArch64.

AArch32 System register NMRR bits [31:0] (NMRR_S) are architecturally mapped to AArch32 System register [MAIR1[31:0]](AArch32-mair1.md) (MAIR1_S) when EL3 is using AArch32.

AArch32 System register NMRR bits [31:0] (NMRR_NS) are architecturally mapped to AArch32 System register [MAIR1[31:0]](AArch32-mair1.md) (MAIR1_NS) when EL3 is using AArch32.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to NMRR are **UNDEFINED**.

[MAIR1](AArch32-mair1.md) and NMRR are the same register, with a different view depending on the value of [TTBCR](AArch32-ttbcr.md).EAE:

- When it is set to 0, the register is as described in NMRR.
- When it is set to 1, the register is as described in [MAIR1](AArch32-mair1.md).

### Attributes

NMRR is a 32-bit register.

This register has the following instances:

- NMRR, when EL3 is not implemented or FEAT_AA64 is implemented.
- NMRR_S, when FEAT_AA32EL3 is implemented.
- NMRR_NS, when FEAT_AA32EL3 is implemented.

## Field descriptions

### When TTBCR.EAE == '0':

| Bits | Field |
| --- | --- |
| `[31:30]` | OR7 |
| `[29:28]` | OR6 |
| `[27:26]` | OR5 |
| `[25:24]` | OR4 |
| `[23:22]` | OR3 |
| `[21:20]` | OR2 |
| `[19:18]` | OR1 |
| `[17:16]` | OR0 |
| `[15:14]` | IR7 |
| `[13:12]` | IR6 |
| `[11:10]` | IR5 |
| `[9:8]` | IR4 |
| `[7:6]` | IR3 |
| `[5:4]` | IR2 |
| `[3:2]` | IR1 |
| `[1:0]` | IR0 |

#### OR<n>, bits [2n+17:2n+16], for n = 7 to 0

Outer Cacheable property mapping for memory attributes n, if the region is mapped as Normal memory by the [PRRR](AArch32-prrr.md).TR\<n\> entry. n is the value of the TEX[0], C, and B bits concatenated.

| OR\<n\> | Meaning |
| --- | --- |
| 0b00 | Region is Non-cacheable. |
| 0b01 | Region is Write-Back, Write-Allocate. |
| 0b10 | Region is Write-Through, no Write-Allocate. |
| 0b11 | Region is Write-Back, no Write-Allocate. |

The meaning of the field with n = 6 is **IMPLEMENTATION DEFINED** and might differ from the meaning given here. This is because the meaning of the attribute combination {TEX[0] = 1, C = 1, B = 0} is **IMPLEMENTATION DEFINED**.

When FEAT_XS is implemented, stage 1 Outer Write-Back Cacheable memory types have the XS attribute set to 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### IR<n>, bits [2n+1:2n], for n = 7 to 0

Inner Cacheable property mapping for memory attributes n, if the region is mapped as Normal memory by the [PRRR](AArch32-prrr.md).TR\<n\> entry. n is the value of the TEX[0], C, and B bits concatenated.

| IR\<n\> | Meaning |
| --- | --- |
| 0b00 | Region is Non-cacheable. |
| 0b01 | Region is Write-Back, Write-Allocate. |
| 0b10 | Region is Write-Through, no Write-Allocate. |
| 0b11 | Region is Write-Back, no Write-Allocate. |

The meaning of the field with n = 6 is **IMPLEMENTATION DEFINED** and might differ from the meaning given here. This is because the meaning of the attribute combination {TEX[0] = 1, C = 1, B = 0} is **IMPLEMENTATION DEFINED**.

When FEAT_XS is implemented, stage 1 Inner Write-Back Cacheable memory types have the XS attribute set to 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1010, CRm = 0b0010, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T10 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T10 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TRVM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TRVM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        if TTBCR().EAE == '1' then
            R(t) = MAIR1_NS();
        else
            R(t) = NMRR_NS();
        end;
    else
        if TTBCR().EAE == '1' then
            R(t) = MAIR1();
        else
            R(t) = NMRR();
        end;
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        if TTBCR().EAE == '1' then
            R(t) = MAIR1_NS();
        else
            R(t) = NMRR_NS();
        end;
    else
        if TTBCR().EAE == '1' then
            R(t) = MAIR1();
        else
            R(t) = NMRR();
        end;
    end;
elsif PSTATE.EL == EL3 then
    if TTBCR().EAE == '1' then
        if SCR().NS == '0' then
            R(t) = MAIR1_S();
        else
            R(t) = MAIR1_NS();
        end;
    else
        if SCR().NS == '0' then
            R(t) = NMRR_S();
        else
            R(t) = NMRR_NS();
        end;
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1010, CRm = 0b0010, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T10 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T10 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TVM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TVM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        if TTBCR().EAE == '1' then
            MAIR1_NS() = R(t);
        else
            NMRR_NS() = R(t);
        end;
    else
        if TTBCR().EAE == '1' then
            MAIR1() = R(t);
        else
            NMRR() = R(t);
        end;
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        if TTBCR().EAE == '1' then
            MAIR1_NS() = R(t);
        else
            NMRR_NS() = R(t);
        end;
    else
        if TTBCR().EAE == '1' then
            MAIR1() = R(t);
        else
            NMRR() = R(t);
        end;
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' && CP15SDISABLE == HIGH then
        Undefined();
    elsif SCR().NS == '0' && CP15SDISABLE2 == HIGH then
        Undefined();
    else
        if TTBCR().EAE == '1' then
            if SCR().NS == '0' then
                MAIR1_S() = R(t);
            else
                MAIR1_NS() = R(t);
            end;
        else
            if SCR().NS == '0' then
                NMRR_S() = R(t);
            else
                NMRR_NS() = R(t);
            end;
        end;
    end;
end;
```
