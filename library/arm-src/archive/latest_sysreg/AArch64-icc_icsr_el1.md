# ICC_ICSR_EL1 — Interrupt Controller Interrupt Configuration and State Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_icsr_el1.html)

Reports the configuration and state of the INTID specified to a previous GIC request interrupt configuration instruction.

### Configuration

This register is present only when FEAT_GCIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_ICSR_EL1 are **UNDEFINED**.

### Attributes

ICC_ICSR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:32]` | IAFFID |
| `[31:16]` | RES0 |
| `[15:11]` | Priority |
| `[10:6]` | RES0 |
| `[5]` | HM |
| `[4]` | Active |
| `[3]` | IRM |
| `[2]` | Pending |
| `[1]` | Enabled |
| `[0]` | F |

#### Bits [63:48]

Reserved, **RES0**.

#### IAFFID, bits [47:32]

The interrupt Affinity value.

The IRS may support fewer than 16 bits of IAFFID. Upper bits not implemented by the IRS are returned as zero.

When IRM is 1, this field is **IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### Bits [31:16]

Reserved, **RES0**.

#### Priority, bits [15:11]

The priority of the interrupt.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### Bits [10:6]

Reserved, **RES0**.

#### HM, bit [5]

The Handling mode of the interrupt.

| HM | Meaning |
| --- | --- |
| 0b0 | Edge |
| 0b1 | Level |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### Active, bit [4]

The interrupt Active state.

| Active | Meaning |
| --- | --- |
| 0b0 | Inactive |
| 0b1 | Active |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### IRM, bit [3]

Interrupt Routing mode.

| IRM | Meaning |
| --- | --- |
| 0b0 | Targeted. |
| 0b1 | 1ofN. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### Pending, bit [2]

The interrupt Pending state.

| Pending | Meaning |
| --- | --- |
| 0b0 | Not pending |
| 0b1 | Pending |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### Enabled, bit [1]

The interrupt individual enable.

| Enabled | Meaning |
| --- | --- |
| 0b0 | Disabled |
| 0b1 | Enabled |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### F, bit [0]

Indicates whether the IRS returned valid data.

| F | Meaning |
| --- | --- |
| 0b0 | Request completed successfully. |
| 0b1 | Request did not complete successfully. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_ICSR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1010, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().IMO == '1' && IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1' then
        Undefined();
    elsif EL2Enabled() && ICH_HFGRTR_EL2().ICC_ICSR_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = ICC_ICSR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICC_ICSR_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICC_ICSR_EL1();
end;
```

```asm
MSR ICC_ICSR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1010, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().IMO == '1' && IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1' then
        Undefined();
    elsif EL2Enabled() && ICH_HFGWTR_EL2().ICC_ICSR_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        ICC_ICSR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    ICC_ICSR_EL1() = X{64}(t);
elsif PSTATE.EL == EL3 then
    ICC_ICSR_EL1() = X{64}(t);
end;
```
