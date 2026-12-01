# HCR2 — Hyp Configuration Register 2

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-hcr2.html)

Provides additional configuration controls for virtualization.

### Configuration

AArch32 System register HCR2 bits [31:0] are architecturally mapped to AArch64 System register [HCR_EL2[63:32]](AArch64-hcr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to HCR2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

HCR2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:23]` | RES0 |
| `[22]` | TTLBIS |
| `[21]` | RES0 |
| `[20]` | TOCU |
| `[19]` | RES0 |
| `[18]` | TICAB |
| `[17]` | TID4 |
| `[16:7]` | RES0 |
| `[6]` | RES0 |
| `[5]` | TEA |
| `[4]` | TERR |
| `[3:2]` | RES0 |
| `[1]` | ID |
| `[0]` | CD |

#### Bits [31:23]

Reserved, **RES0**.

#### TTLBIS, bit [22] when FEAT_EVT is implemented

Trap TLB maintenance instructions that operate on the Inner Shareable domain. Traps execution of the following TLB maintenance instructions at EL1 to EL2:

[TLBIALLIS](AArch32-tlbiallis.md), [TLBIASIDIS](AArch32-tlbiasidis.md), [TLBIMVAAIS](AArch32-tlbimvaais.md), [TLBIMVAALIS](AArch32-tlbimvaalis.md), [TLBIMVAIS](AArch32-tlbimvais.md), and [TLBIMVALIS](AArch32-tlbimvalis.md)

| TTLBIS | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Non-secure EL1 execution of the specified TLB maintenance instructions is trapped to EL2. |

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [21]

Reserved, **RES0**.

#### TOCU, bit [20] when FEAT_EVT is implemented

Trap cache maintenance instructions that operate to the Point of Unification. Traps execution of [DCCMVAU](AArch32-dccmvau.md), [ICIALLU](AArch32-iciallu.md), and [ICIMVAU](AArch32-icimvau.md) at EL1 to EL2.

| TOCU | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Non-secure execution of the specified cache maintenance instructions is trapped to EL2. |

If the Point of Unification is before any level of data cache, it is **IMPLEMENTATION DEFINED** whether the execution of any data or unified cache clean by VA to the Point of Unification instruction can be trapped when the value of this control is 1.

If the Point of Unification is before any level of instruction cache, it is **IMPLEMENTATION DEFINED** whether the execution of any instruction cache invalidate to the Point of Unification instruction can be trapped when the value of this control is 1.

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [19]

Reserved, **RES0**.

#### TICAB, bit [18] when FEAT_EVT is implemented

Trap ICIALLUIS cache maintenance instructions. Traps execution of those cache maintenance instructions at EL1 to EL2.

This applies to the following instructions:

[ICIALLUIS](AArch32-icialluis.md).

| TICAB | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Non-secure EL1 execution of the specified cache maintenance instructions is trapped to EL2. |

If the Point of Unification is before any level of instruction cache, it is **IMPLEMENTATION DEFINED** whether the execution of any instruction cache invalidate to the Point of Unification instruction can be trapped when the value of this control is 1.

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TID4, bit [17] when FEAT_EVT is implemented

Trap ID group 4. Traps the following register accesses to EL2:

- EL1 reads of [CCSIDR](AArch32-ccsidr.md), [CCSIDR2](AArch32-ccsidr2.md), [CLIDR](AArch32-clidr.md), and [CSSELR](AArch32-csselr.md).
- EL1 writes to [CSSELR](AArch32-csselr.md).

| TID4 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | The specified Non-secure EL1 and EL0 accesses to ID group 4 registers are trapped to EL2. |

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [16:7]

Reserved, **RES0**.

#### Bit [6]

> This bit was previously the MIOCNCE control.

Reserved, **RES0**.

#### TEA, bit [5] when FEAT_RAS is implemented

Route synchronous External abort exceptions from EL0 and EL1 to EL2.

| TEA | Meaning |
| --- | --- |
| 0b0 | Does not route synchronous External abort exceptions from Non-secure EL0 and EL1 to EL2. |
| 0b1 | Route synchronous External abort exceptions from Non-secure EL0 and EL1 to EL2, if not routed to EL3. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TERR, bit [4] when FEAT_RAS is implemented

Trap Error record accesses from EL1 to EL2. Traps MRC or MCR accesses, reported using EC syndrome value `0x03`, and MRRC or MCRR accesses, reported using EC syndrome value `0x04`, to the following registers from EL1 to EL2:

[ERRIDR](AArch32-erridr.md), [ERRSELR](AArch32-errselr.md), [ERXADDR](AArch32-erxaddr.md), [ERXADDR2](AArch32-erxaddr2.md), [ERXCTLR](AArch32-erxctlr.md), [ERXCTLR2](AArch32-erxctlr2.md), [ERXFR](AArch32-erxfr.md), [ERXFR2](AArch32-erxfr2.md), [ERXMISC0](AArch32-erxmisc0.md), [ERXMISC1](AArch32-erxmisc1.md), [ERXMISC2](AArch32-erxmisc2.md), [ERXMISC3](AArch32-erxmisc3.md), and [ERXSTATUS](AArch32-erxstatus.md).

When FEAT_RASv1p1 is implemented, [ERXMISC4](AArch32-erxmisc4.md), [ERXMISC5](AArch32-erxmisc5.md), [ERXMISC6](AArch32-erxmisc6.md), and [ERXMISC7](AArch32-erxmisc7.md).

| TERR | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Accesses to the specified registers from EL1 generate a Trap exception to EL2. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [3:2]

Reserved, **RES0**.

#### ID, bit [1]

Stage 2 Instruction access cacheability disable. For the Non-secure PL1&0 translation regime, when [HCR](AArch32-hcr.md).VM==1, this control forces all stage 2 translations for instruction accesses to Normal memory to be Non-cacheable.

| ID | Meaning |
| --- | --- |
| 0b0 | This control has no effect on stage 2 of the Non-secure PL1&0 translation regime. |
| 0b1 | For the Non-secure PL1&0 translation regime, forces all stage 2 translations for instruction accesses to Normal memory to be Non-cacheable. |

This bit has no effect on the EL2 translation regime.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### CD, bit [0]

Stage 2 Data access cacheability disable. When [HCR](AArch32-hcr.md).VM==1, this forces all stage 2 translations for data accesses and translation table walks to Normal memory to be Non-cacheable for the Non-secure PL1&0 translation regime.

| CD | Meaning |
| --- | --- |
| 0b0 | This control has no effect on stage 2 of the Non-secure PL1&0 translation regime for data accesses and translation table walks. |
| 0b1 | For the Non-secure PL1&0 translation regime, forces all stage 2 translations for data accesses and translation table walks to Normal memory to be Non-cacheable. |

This bit has no effect on the EL2 translation regime.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0001, CRm = 0b0001, opc2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = HCR2();
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        R(t) = HCR2();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0001, CRm = 0b0001, opc2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    HCR2() = R(t);
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        HCR2() = R(t);
    end;
end;
```
