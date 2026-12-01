# ICH_ELRSR — Interrupt Controller Empty List Register Status Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ich_elrsr.html)

Indicates which List registers contain valid interrupts.

### Configuration

AArch32 System register ICH_ELRSR bits [31:0] are architecturally mapped to AArch64 System register [ICH_ELRSR_EL2[31:0]](AArch64-ich_elrsr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented, GICv3 is implemented, and (EL2 is implemented or EL3 is implemented). Otherwise, direct accesses to ICH_ELRSR are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_ELRSR is a 32-bit register.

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

Status bit for List register \<n\>, [ICH_LR\<n\>](AArch32-ich_lrn.md):

| Status\<n\> | Meaning |
| --- | --- |
| 0b0 | List register [ICH_LR\<n\>](AArch32-ich_lrn.md), if implemented, contains a valid interrupt. Using this List register can result in overwriting a valid interrupt. |
| 0b1 | List register [ICH_LR\<n\>](AArch32-ich_lrn.md) does not contain a valid interrupt. The List register is empty and can be used without overwriting a valid interrupt or losing an EOI maintenance interrupt. |

For any List register \<n\>, the corresponding status bit is set to 1 if [ICH_LRC\<n\>](AArch32-ich_lrcn.md).State is `0b00` and either [ICH_LRC\<n\>](AArch32-ich_lrcn.md).HW is 1 or [ICH_LRC\<n\>](AArch32-ich_lrcn.md).EOI (bit [9]) is 0.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b1011, opc2 = 0b101)`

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
        R(t) = ICH_ELRSR();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif ICC_MSRE().SRE == '0' then
        Undefined();
    else
        R(t) = ICH_ELRSR();
    end;
end;
```
