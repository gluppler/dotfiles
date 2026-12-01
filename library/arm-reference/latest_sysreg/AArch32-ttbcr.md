# TTBCR — Translation Table Base Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ttbcr.html)

The control register for stage 1 of the PL1&0 translation regime. Its controls include:

- Where the VA range is split between addresses translated using [TTBR0](AArch32-ttbr0.md) and addresses translated using [TTBR1](AArch32-ttbr1.md).
- The translation table format used by this stage of translation.

From Armv8.2, when the value of TTBCR.{EAE, T2E} is {1, 1}, TTBCR is used with [TTBCR2](AArch32-ttbcr2.md).

### Configuration

This register is banked between TTBCR and TTBCR_S and TTBCR_NS.

AArch32 System register TTBCR bits [31:0] are architecturally mapped to AArch64 System register [TCR_EL1[31:0]](AArch64-tcr_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to TTBCR are **UNDEFINED**.

The current translation table format determines which format of the register is used.

Some RW fields of this register have defined reset values. These apply only if the PE resets into an Exception level that is using AArch32. If the PE resets into EL3 using AArch32, then:

- The EAE bit resets to 0 in both the Secure and the Non-secure instances of the register.
- Other reset values apply only to the Secure instance of the register.

### Attributes

TTBCR is a 32-bit register.

This register has the following instances:

- TTBCR, when EL3 is not implemented or FEAT_AA64 is implemented.
- TTBCR_S, when FEAT_AA32EL3 is implemented.
- TTBCR_NS, when FEAT_AA32EL3 is implemented.

## Field descriptions

### When TTBCR.EAE == '0':

| Bits | Field |
| --- | --- |
| `[31]` | EAE |
| `[30:6]` | RES0 |
| `[5]` | PD1 |
| `[4]` | PD0 |
| `[3]` | RES0 |
| `[2:0]` | N |

#### EAE, bit [31]

Extended Address Enable.

| EAE | Meaning |
| --- | --- |
| 0b0 | Use the VMSAv8-32 translation system with the Short-descriptor translation table format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bits [30:6]

Reserved, **RES0**.

#### PD1, bit [5]

Translation table walk disable for translations using [TTBR1](AArch32-ttbr1.md). This bit controls whether a translation table walk is performed on a TLB miss, for an address that is translated using [TTBR1](AArch32-ttbr1.md).

| PD1 | Meaning |
| --- | --- |
| 0b0 | Perform translation table walks using [TTBR1](AArch32-ttbr1.md). |
| 0b1 | A TLB miss on an address that is translated using [TTBR1](AArch32-ttbr1.md) generates a Translation fault. No translation table walk is performed. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### PD0, bit [4]

Translation table walk disable for translations using [TTBR0](AArch32-ttbr0.md). This bit controls whether a translation table walk is performed on a TLB miss for an address that is translated using [TTBR0](AArch32-ttbr0.md).

| PD0 | Meaning |
| --- | --- |
| 0b0 | Perform translation table walks using [TTBR0](AArch32-ttbr0.md). |
| 0b1 | A TLB miss on an address that is translated using [TTBR0](AArch32-ttbr0.md) generates a Translation fault. No translation table walk is performed. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bit [3]

Reserved, **RES0**.

#### N, bits [2:0]

Indicate the width of the base address held in [TTBR0](AArch32-ttbr0.md). In [TTBR0](AArch32-ttbr0.md), the base address field is bits[31:14-N]. The value of N also determines:

- Whether [TTBR0](AArch32-ttbr0.md) or [TTBR1](AArch32-ttbr1.md) is used as the base address for translation table walks.
- The size of the translation table pointed to by [TTBR0](AArch32-ttbr0.md).

N can take any value from 0 to 7, that is, from `0b000` to `0b111`.

When N has its reset value of 0, the translation table base is compatible with Armv5 and Armv6.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'000'`.

### When TTBCR.EAE == '1':

| Bits | Field |
| --- | --- |
| `[31]` | EAE |
| `[30]` | IMPLEMENTATION DEFINED |
| `[29:28]` | SH1 |
| `[27:26]` | ORGN1 |
| `[25:24]` | IRGN1 |
| `[23]` | EPD1 |
| `[22]` | A1 |
| `[21:19]` | RES0 |
| `[18:16]` | T1SZ |
| `[15:14]` | RES0 |
| `[13:12]` | SH0 |
| `[11:10]` | ORGN0 |
| `[9:8]` | IRGN0 |
| `[7]` | EPD0 |
| `[6]` | T2E |
| `[5:3]` | RES0 |
| `[2:0]` | T0SZ |

#### EAE, bit [31]

Extended Address Enable.

| EAE | Meaning |
| --- | --- |
| 0b1 | Use the VMSAv8-32 translation system with the Long-descriptor translation table format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### IMPLEMENTATION DEFINED, bit [30]

**IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### SH1, bits [29:28]

Shareability attribute for memory associated with translation table walks using [TTBR1](AArch32-ttbr1.md).

| SH1 | Meaning |
| --- | --- |
| 0b00 | Non-shareable. |
| 0b10 | Outer Shareable. |
| 0b11 | Inner Shareable. |

Other values are reserved. The effect of programming this field to a Reserved value is that behavior is **CONSTRAINED UNPREDICTABLE**.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'00'`.

#### ORGN1, bits [27:26]

Outer Cacheability attribute for memory associated with translation table walks using [TTBR1](AArch32-ttbr1.md).

| ORGN1 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Outer Non-cacheable. |
| 0b01 | Normal memory, Outer Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Outer Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Outer Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'00'`.

#### IRGN1, bits [25:24]

Inner Cacheability attribute for memory associated with translation table walks using [TTBR1](AArch32-ttbr1.md).

| IRGN1 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Inner Non-cacheable. |
| 0b01 | Normal memory, Inner Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Inner Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Inner Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'00'`.

#### EPD1, bit [23]

Translation table walk disable for translations using [TTBR1](AArch32-ttbr1.md). This bit controls whether a translation table walk is performed on a TLB miss, for an address that is translated using [TTBR1](AArch32-ttbr1.md).

| EPD1 | Meaning |
| --- | --- |
| 0b0 | Perform translation table walks using [TTBR1](AArch32-ttbr1.md). |
| 0b1 | A TLB miss on an address that is translated using [TTBR1](AArch32-ttbr1.md) generates a Translation fault. No translation table walk is performed. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### A1, bit [22]

Selects whether [TTBR0](AArch32-ttbr0.md) or [TTBR1](AArch32-ttbr1.md) defines the ASID.

| A1 | Meaning |
| --- | --- |
| 0b0 | [TTBR0](AArch32-ttbr0.md).ASID defines the ASID. |
| 0b1 | [TTBR1](AArch32-ttbr1.md).ASID defines the ASID. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bits [21:19]

Reserved, **RES0**.

#### T1SZ, bits [18:16]

See 'Selecting between TTBR0 and TTBR1, VMSAv8-32 Long-descriptor translation table format' for how TTBCR.{T1SZ, T0SZ} determine the input address ranges and memory region sizes translated using [TTBR0](AArch32-ttbr0.md) and [TTBR1](AArch32-ttbr1.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'000'`.

#### Bits [15:14]

Reserved, **RES0**.

#### SH0, bits [13:12]

Shareability attribute for memory associated with translation table walks using [TTBR0](AArch32-ttbr0.md).

| SH0 | Meaning |
| --- | --- |
| 0b00 | Non-shareable |
| 0b10 | Outer Shareable |
| 0b11 | Inner Shareable |

Other values are reserved. The effect of programming this field to a Reserved value is that behavior is **CONSTRAINED UNPREDICTABLE**.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'00'`.

#### ORGN0, bits [11:10]

Outer Cacheability attribute for memory associated with translation table walks using [TTBR0](AArch32-ttbr0.md).

| ORGN0 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Outer Non-cacheable. |
| 0b01 | Normal memory, Outer Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Outer Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Outer Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'00'`.

#### IRGN0, bits [9:8]

Inner Cacheability attribute for memory associated with translation table walks using [TTBR0](AArch32-ttbr0.md).

| IRGN0 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Inner Non-cacheable. |
| 0b01 | Normal memory, Inner Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Inner Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Inner Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'00'`.

#### EPD0, bit [7]

Translation table walk disable for translations using [TTBR0](AArch32-ttbr0.md). This bit controls whether a translation table walk is performed on a TLB miss, for an address that is translated using [TTBR0](AArch32-ttbr0.md).

| EPD0 | Meaning |
| --- | --- |
| 0b0 | Perform translation table walks using [TTBR0](AArch32-ttbr0.md). |
| 0b1 | A TLB miss on an address that is translated using [TTBR0](AArch32-ttbr0.md) generates a Translation fault. No translation table walk is performed. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### T2E, bit [6] when FEAT_AA32HPD is implemented

TTBCR2 Enable.

| T2E | Meaning |
| --- | --- |
| 0b0 | [TTBCR2](AArch32-ttbcr2.md) is disabled. The contents of [TTBCR2](AArch32-ttbcr2.md) are treated as 0 for all purposes other than reading or writing the register. |
| 0b1 | [TTBCR2](AArch32-ttbcr2.md) is enabled. |

If TTBCR.EAE==0, then the behavior is as if the bit is 0.

#### Otherwise

Reserved, **RES0**.

#### Bits [5:3]

Reserved, **RES0**.

#### T0SZ, bits [2:0]

See 'Selecting between TTBR0 and TTBR1, VMSAv8-32 Long-descriptor translation table format' for how TTBCR.{T1SZ, T0SZ} determine the input address ranges and memory region sizes translated using [TTBR0](AArch32-ttbr0.md) and [TTBR1](AArch32-ttbr1.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'000'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0010, CRm = 0b0000, opc2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T2 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T2 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TRVM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TRVM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        R(t) = TTBCR_NS();
    else
        R(t) = TTBCR();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        R(t) = TTBCR_NS();
    else
        R(t) = TTBCR();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        R(t) = TTBCR_S();
    else
        R(t) = TTBCR_NS();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0010, CRm = 0b0000, opc2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T2 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T2 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TVM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TVM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        TTBCR_NS() = R(t);
    else
        TTBCR() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        TTBCR_NS() = R(t);
    else
        TTBCR() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' && CP15SDISABLE == HIGH then
        Undefined();
    elsif SCR().NS == '0' && CP15SDISABLE2 == HIGH then
        Undefined();
    else
        if SCR().NS == '0' then
            TTBCR_S() = R(t);
        else
            TTBCR_NS() = R(t);
        end;
    end;
end;
```
