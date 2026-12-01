# ICH_EISR — Interrupt Controller End of Interrupt Status Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ich_eisr.html)

Indicates which List registers have outstanding EOI maintenance interrupts.

### Configuration

AArch32 System register ICH_EISR bits [31:0] are architecturally mapped to AArch64 System register [ICH_EISR_EL2[31:0]](AArch64-ich_eisr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented, GICv3 is implemented, and (EL2 is implemented or EL3 is implemented). Otherwise, direct accesses to ICH_EISR are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_EISR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15]` | Status15 |
| `[14]` | Status14 |
| `[13]` | Status13 |
| `[12]` | Status12 |
| `[11]` | Status11 |
| `[10]` | Status10 |
| `[9]` | Status9 |
| `[8]` | Status8 |
| `[7]` | Status7 |
| `[6]` | Status6 |
| `[5]` | Status5 |
| `[4]` | Status4 |
| `[3]` | Status3 |
| `[2]` | Status2 |
| `[1]` | Status1 |
| `[0]` | Status0 |

#### Bits [31:16]

Reserved, **RES0**.

#### Status<n>, bit [n], for n = 15 to 0

EOI maintenance interrupt status bit for List register \<n\>:

| Status\<n\> | Meaning |
| --- | --- |
| 0b0 | List register \<n\>, [ICH_LR\<n\>](AArch32-ich_lrn.md), does not have an EOI maintenance interrupt. |
| 0b1 | List register \<n\>, [ICH_LR\<n\>](AArch32-ich_lrn.md), has an EOI maintenance interrupt that has not been handled. |

For any ICH_LR\<n\>, the corresponding status bit is set to 1 if all of the following are true:

- [ICH_LRC\<n\>](AArch32-ich_lrcn.md).State is `0b00`.
- [ICH_LRC\<n\>](AArch32-ich_lrcn.md).HW is 0.
- [ICH_LRC\<n\>](AArch32-ich_lrcn.md).EOI (bit [9]) is 1, indicating that when the interrupt corresponding to that List register is deactivated, a maintenance interrupt is asserted.

The reset behavior of this field is:

- On a Warm reset, this field resets to the expression `0x0000`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b1011, opc2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL2) && IsFeatureImplemented(FEAT_GICv3) && (HaveEL(EL2) || HaveEL(EL3))) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_HSRE().SRE == '0' then
        Undefined();
    else
        R(t) = ICH_EISR();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif ICC_MSRE().SRE == '0' then
        Undefined();
    else
        R(t) = ICH_EISR();
    end;
end;
```
