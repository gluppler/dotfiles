# ICC_IGRPEN1_EL3 — Interrupt Controller Interrupt Group 1 Enable Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_igrpen1_el3.html)

Controls whether Group 1 interrupts are enabled or not.

### Configuration

This register is present only when GICv3 is implemented, EL3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_IGRPEN1_EL3 are **UNDEFINED**.

### Attributes

ICC_IGRPEN1_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:2]` | RES0 |
| `[1]` | EnableGrp1S |
| `[0]` | EnableGrp1NS |

#### Bits [63:2]

Reserved, **RES0**.

#### EnableGrp1S, bit [1]

Enables Group 1 interrupts for the Secure state.

| EnableGrp1S | Meaning |
| --- | --- |
| 0b0 | Secure Group 1 interrupts are disabled. |
| 0b1 | Secure Group 1 interrupts are enabled. |

The Secure [ICC_IGRPEN1_EL1](AArch64-icc_igrpen1_el1.md).Enable bit is a read/write alias of the ICC_IGRPEN1_EL3.EnableGrp1S bit.

If the highest priority pending interrupt for that PE is a Group 1 interrupt using 1 of N model, then the interrupt will target another PE as a result of the Enable bit changing from 1 to 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### EnableGrp1NS, bit [0]

Enables Group 1 interrupts for the Non-secure state.

| EnableGrp1NS | Meaning |
| --- | --- |
| 0b0 | Non-secure Group 1 interrupts are disabled. |
| 0b1 | Non-secure Group 1 interrupts are enabled. |

The Non-secure [ICC_IGRPEN1_EL1](AArch64-icc_igrpen1_el1.md).Enable bit is a read/write alias of the ICC_IGRPEN1_EL3.EnableGrp1NS bit.

If the highest priority pending interrupt for that PE is a Group 1 interrupt using 1 of N model, then the interrupt will target another PE as a result of the Enable bit changing from 1 to 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_IGRPEN1_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1100, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_GICv3) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = ICC_IGRPEN1_EL3();
    end;
end;
```

```asm
MSR ICC_IGRPEN1_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1100, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_GICv3) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        ICC_IGRPEN1_EL3() = X{64}(t);
    end;
end;
```
