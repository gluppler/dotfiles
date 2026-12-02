# ICC_SRE_EL3 — Interrupt Controller System Register Enable Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_sre_el3.html)

Controls whether the System register interface or the memory-mapped interface to the GIC CPU interface is used for EL3.

### Configuration

This register is present only when GICv3 is implemented, EL3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_SRE_EL3 are **UNDEFINED**.

### Attributes

ICC_SRE_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:4]` | RES0 |
| `[3]` | Enable |
| `[2]` | DIB |
| `[1]` | DFB |
| `[0]` | SRE |

#### Bits [63:4]

Reserved, **RES0**.

#### Enable, bit [3]

Enable. Enables lower Exception level access to [ICC_SRE_EL1](AArch64-icc_sre_el1.md) and [ICC_SRE_EL2](AArch64-icc_sre_el2.md).

| Enable | Meaning |
| --- | --- |
| 0b0 | EL1 accesses to [ICC_SRE_EL1](AArch64-icc_sre_el1.md) trap to EL3, unless these accesses are trapped to EL2 as a result of [ICC_SRE_EL2](AArch64-icc_sre_el2.md).Enable == 0.<br>EL2 accesses to [ICC_SRE_EL1](AArch64-icc_sre_el1.md) and [ICC_SRE_EL2](AArch64-icc_sre_el2.md) trap to EL3. |
| 0b1 | EL1 accesses to [ICC_SRE_EL1](AArch64-icc_sre_el1.md) do not trap to EL3.<br>EL2 accesses to [ICC_SRE_EL1](AArch64-icc_sre_el1.md) and [ICC_SRE_EL2](AArch64-icc_sre_el2.md) do not trap to EL3. |

If ICC_SRE_EL3.SRE is RAO/WI, an implementation is permitted to make the Enable bit RAO/WI.

If ICC_SRE_EL3.SRE is 0, the Enable bit behaves as 1 for all purposes other than reading the value of the bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### DIB, bit [2]

Disable IRQ bypass.

| DIB | Meaning |
| --- | --- |
| 0b0 | IRQ bypass enabled. |
| 0b1 | IRQ bypass disabled. |

In systems that do not support IRQ bypass, this bit is RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### DFB, bit [1]

Disable FIQ bypass.

| DFB | Meaning |
| --- | --- |
| 0b0 | FIQ bypass enabled. |
| 0b1 | FIQ bypass disabled. |

In systems that do not support FIQ bypass, this bit is RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### SRE, bit [0]

System Register Enable.

| SRE | Meaning |
| --- | --- |
| 0b0 | The memory-mapped interface must be used. Access at EL3 to any ICH_* or ICC_* register other than [ICC_SRE_EL1](AArch64-icc_sre_el1.md), [ICC_SRE_EL2](AArch64-icc_sre_el2.md), or ICC_SRE_EL3 is trapped to EL3 |
| 0b1 | The System register interface to the ICH_* registers and the EL1, EL2, and EL3 ICC_* registers is enabled for EL3. |

If software changes this bit from 1 to 0, the results are **UNPREDICTABLE**.

If Realm Management Extension is implemented, this field is RAO/WI.

FEAT_GICv3 implementations that do not require GICv2 compatibility might choose to make this bit RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

This register is always System register accessible.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_SRE_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1100, op2 = 0b101)`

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
    X{64}(t) = ICC_SRE_EL3();
end;
```

```asm
MSR ICC_SRE_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1100, op2 = 0b101)`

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
    ICC_SRE_EL3() = X{64}(t);
end;
```
