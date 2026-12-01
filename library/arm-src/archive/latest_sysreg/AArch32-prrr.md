# PRRR — Primary Region Remap Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-prrr.html)

Controls the top-level mapping of the TEX[0], C, and B memory region attributes.

### Configuration

This register is banked between PRRR and PRRR_S and PRRR_NS.

AArch32 System register PRRR bits [31:0] are architecturally mapped to AArch64 System register [MAIR_EL1[31:0]](AArch64-mair_el1.md) when (EL3 is not implemented or EL3 is using AArch64) and TTBCR.EAE == '0'.

AArch32 System register PRRR bits [31:0] are architecturally mapped to AArch32 System register [MAIR0[31:0]](AArch32-mair0.md) when EL3 is not implemented or EL3 is using AArch64.

AArch32 System register PRRR bits [31:0] (PRRR_S) are architecturally mapped to AArch32 System register [MAIR0[31:0]](AArch32-mair0.md) (MAIR0_S) when EL3 is using AArch32.

AArch32 System register PRRR bits [31:0] (PRRR_NS) are architecturally mapped to AArch32 System register [MAIR0[31:0]](AArch32-mair0.md) (MAIR0_NS) when EL3 is using AArch32.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to PRRR are **UNDEFINED**.

[MAIR0](AArch32-mair0.md) and PRRR are the same register, with a different view depending on the value of [TTBCR](AArch32-ttbcr.md).EAE:

- When it is set to 0, the register is as described in PRRR.
- When it is set to 1, the register is as described in [MAIR0](AArch32-mair0.md).

### Attributes

PRRR is a 32-bit register.

This register has the following instances:

- PRRR, when EL3 is not implemented or FEAT_AA64 is implemented.
- PRRR_S, when FEAT_AA32EL3 is implemented.
- PRRR_NS, when FEAT_AA32EL3 is implemented.

## Field descriptions

### When TTBCR.EAE == '0':

| Bits | Field |
| --- | --- |
| `[31]` | NOS7 |
| `[30]` | NOS6 |
| `[29]` | NOS5 |
| `[28]` | NOS4 |
| `[27]` | NOS3 |
| `[26]` | NOS2 |
| `[25]` | NOS1 |
| `[24]` | NOS0 |
| `[23:20]` | RES0 |
| `[19]` | NS1 |
| `[18]` | NS0 |
| `[17]` | DS1 |
| `[16]` | DS0 |
| `[15:14]` | TR7 |
| `[13:12]` | TR6 |
| `[11:10]` | TR5 |
| `[9:8]` | TR4 |
| `[7:6]` | TR3 |
| `[5:4]` | TR2 |
| `[3:2]` | TR1 |
| `[1:0]` | TR0 |

#### NOS<n>, bit [n+24], for n = 7 to 0

Not Outer Shareable. NOS\<n\> is the Outer Shareable property for memory attributes n, if the region is mapped as Normal memory that is not Inner Non-cacheable, Outer Non-cacheable, and the appropriate PRRR.{NS0, NS1} field identifies the region as shareable. n is the value of the concatenation of the {TEX[0], C, B} bits from the Translation table descriptor. The possible values of each NOS\<n\> field other than NOS6 are:

| NOS\<n\> | Meaning |
| --- | --- |
| 0b0 | Memory region is Outer Shareable. |
| 0b1 | Memory region is Inner Shareable. |

The value of this bit is ignored if the region is:

- Device memory
- Normal memory that is at least one of:
  - Inner Non-cacheable, Outer Non-cacheable.
  - Identified by the appropriate PRRR.{NS0, NS1} field as Non-shareable.

The meaning of the NOS6 field is **IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [23:20]

Reserved, **RES0**.

#### NS1, bit [19]

Mapping of S = 1 attribute for Normal memory regions. This field is used in determining the Shareability of a memory region that is mapped to Normal memory and both:

- Is not Inner Non-cacheable, Outer Non-cacheable.
- Has the S bit in the Translation table descriptor set to 1.

| NS1 | Meaning |
| --- | --- |
| 0b0 | Region is Non-shareable. |
| 0b1 | Region is shareable. The value of the appropriate PRRR.NOS\<n\> field determines whether the region is Inner Shareable or Outer Shareable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### NS0, bit [18]

Mapping of S = 0 attribute for Normal memory regions. This field is used in determining the Shareability of a memory region that is mapped to Normal memory and both:

- Is not Inner Non-cacheable, Outer Non-cacheable.
- Has the S bit in the Translation table descriptor set to 0.

| NS0 | Meaning |
| --- | --- |
| 0b0 | Region is Non-shareable. |
| 0b1 | Region is shareable. The value of the appropriate PRRR.NOS\<n\> field determines whether the region is Inner Shareable or Outer Shareable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### DS1, bit [17]

Mapping of S = 1 attribute for Device memory. From Armv8.0, all types of Device memory are Outer Shareable, and therefore this bit is **RES1**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### DS0, bit [16]

Mapping of S = 0 attribute for Device memory. From Armv8.0, all types of Device memory are Outer Shareable, and therefore this bit is **RES1**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### TR<n>, bits [2n+1:2n], for n = 7 to 0

TR\<n\> is the primary TEX mapping for memory attributes n, and defines the mapped memory type for a region with attributes n. n is the value of the concatenation of the {TEX[0], C, B} bits from the Translation table descriptor. The possible values for each field other than TR6 are:

| TR\<n\> | Meaning |
| --- | --- |
| 0b00 | Device-nGnRnE memory |
| 0b01 | Device-nGnRE memory |
| 0b10 | Normal memory |

The value `0b11` is reserved. The effect of programming a field to `0b11` is **CONSTRAINED UNPREDICTABLE**.

The meaning of the TR6 field is **IMPLEMENTATION DEFINED**.

When FEAT_XS is implemented, stage 1 Inner Write-Back Cacheable, Outer Write-Back Cacheable memory types have the XS attribute set to 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1010, CRm = 0b0010, opc2 = 0b000)`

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
            R(t) = MAIR0_NS();
        else
            R(t) = PRRR_NS();
        end;
    else
        if TTBCR().EAE == '1' then
            R(t) = MAIR0();
        else
            R(t) = PRRR();
        end;
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        if TTBCR().EAE == '1' then
            R(t) = MAIR0_NS();
        else
            R(t) = PRRR_NS();
        end;
    else
        if TTBCR().EAE == '1' then
            R(t) = MAIR0();
        else
            R(t) = PRRR();
        end;
    end;
elsif PSTATE.EL == EL3 then
    if TTBCR().EAE == '1' then
        if SCR().NS == '0' then
            R(t) = MAIR0_S();
        else
            R(t) = MAIR0_NS();
        end;
    else
        if SCR().NS == '0' then
            R(t) = PRRR_S();
        else
            R(t) = PRRR_NS();
        end;
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1010, CRm = 0b0010, opc2 = 0b000)`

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
            MAIR0_NS() = R(t);
        else
            PRRR_NS() = R(t);
        end;
    else
        if TTBCR().EAE == '1' then
            MAIR0() = R(t);
        else
            PRRR() = R(t);
        end;
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        if TTBCR().EAE == '1' then
            MAIR0_NS() = R(t);
        else
            PRRR_NS() = R(t);
        end;
    else
        if TTBCR().EAE == '1' then
            MAIR0() = R(t);
        else
            PRRR() = R(t);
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
                MAIR0_S() = R(t);
            else
                MAIR0_NS() = R(t);
            end;
        else
            if SCR().NS == '0' then
                PRRR_S() = R(t);
            else
                PRRR_NS() = R(t);
            end;
        end;
    end;
end;
```
