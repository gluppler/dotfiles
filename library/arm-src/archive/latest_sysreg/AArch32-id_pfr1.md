# ID_PFR1 — Processor Feature Register 1

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-id_pfr1.html)

Gives information about the AArch32 programmers' model.

Must be interpreted with [ID_PFR0](AArch32-id_pfr0.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch32 System register ID_PFR1 bits [31:0] are architecturally mapped to AArch64 System register [ID_PFR1_EL1[31:0]](AArch64-id_pfr1_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_PFR1 are **UNDEFINED**.

### Attributes

ID_PFR1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | GIC |
| `[27:24]` | Virt_frac |
| `[23:20]` | Sec_frac |
| `[19:16]` | GenTimer |
| `[15:12]` | Virtualization |
| `[11:8]` | MProgMod |
| `[7:4]` | Security |
| `[3:0]` | ProgMod |

#### GIC, bits [31:28]

System register GIC CPU interface.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| GIC | Meaning |
| --- | --- |
| 0b0000 | GIC CPU interface System registers not implemented. |
| 0b0001 | System register interface to versions 3.0 and 4.0 of the GIC CPU interface is supported. |
| 0b0011 | System register interface to version 4.1 of the GIC CPU interface is supported. |

All other values are reserved.

FEAT_GICv3 implements the functionality identified by the value '0001'.

FEAT_GICv4p1 implements the functionality identified by the value '0011'.

Access to this field is **RO**.

#### Virt_frac, bits [27:24]

Virtualization fractional field. When the Virtualization field is `0b0000`, determines the support for Virtualization Extensions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Virt_frac | Meaning |
| --- | --- |
| 0b0000 | No Virtualization Extensions are implemented. |
| 0b0001 | The following Virtualization Extensions are implemented:<br>• The [SCR](AArch32-scr.md).SIF bit, if EL3 is implemented.<br>• The modifications to the [SCR](AArch32-scr.md).AW and [SCR](AArch32-scr.md).FW bits described in the Virtualization Extensions, if EL3 is implemented.<br>• The MSR (banked register) and MRS (banked register) instructions.<br>• The ERET instruction. |

All other values are reserved.

In Armv8, the permitted values are:

- `0b0000` when EL2 is implemented.
- `0b0001` when EL2 is not implemented.

This field is valid only when the value of ID_PFR1.Virtualization is 0, otherwise it holds the value `0b0000`.

> The ID_ISAR registers do not identify whether the instructions added by the Virtualization Extensions are implemented.

Access to this field is **RO**.

#### Sec_frac, bits [23:20]

Security fractional field. When the Security field is `0b0000`, determines the support for Security Extensions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Sec_frac | Meaning |
| --- | --- |
| 0b0000 | No Security Extensions are implemented. |
| 0b0001 | The following Security Extensions are implemented:<br>• The [VBAR](AArch32-vbar.md) register.<br>• The [TTBCR](AArch32-ttbcr.md).PD0 and [TTBCR](AArch32-ttbcr.md).PD1 bits. |
| 0b0010 | As for `0b0001`, and the ability to access Secure or Non-secure physical memory is supported. |

All other values are reserved.

In Armv8, the permitted values are:

- `0b0000` when EL3 is implemented.
- `0b0001` or `0b0010` when EL3 is not implemented.

This field is valid only when the value of ID_PFR1.Security is 0, otherwise it holds the value `0b0000`.

Access to this field is **RO**.

#### GenTimer, bits [19:16]

Generic Timer support.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| GenTimer | Meaning |
| --- | --- |
| 0b0000 | Generic Timer is not implemented. |
| 0b0001 | Generic Timer is implemented. |
| 0b0010 | Generic Timer is implemented, and also includes support for [CNTHCTL](AArch32-cnthctl.md).EVNTIS and [CNTKCTL](AArch32-cntkctl.md).EVNTIS fields, and [CNTPCTSS](AArch32-cntpctss.md) and [CNTVCTSS](AArch32-cntvctss.md) counter views. |

All other values are reserved.

FEAT_ECV implements the functionality identified by the value `0b0010`.

In Armv8.0, the only permitted value is `0b0001`.

From Armv8.6, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### Virtualization, bits [15:12]

Virtualization support.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Virtualization | Meaning |
| --- | --- |
| 0b0000 | EL2, Hyp mode, and the HVC instruction not implemented. |
| 0b0001 | EL2, Hyp mode, the HVC instruction, and all the features described by Virt_frac == `0b0001` implemented. |

All other values are reserved.

In Armv8-A, the permitted values are:

- `0b0000` when EL2 is not implemented.
- `0b0001` when EL2 is implemented.

In an implementation that includes EL2, if EL2 cannot use AArch32 but EL1 can use AArch32, then this field has the value `0b0001`.

> The ID_ISARs do not identify whether the HVC instruction is implemented.

Access to this field is **RO**.

#### MProgMod, bits [11:8]

M-profile programmers' model support.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MProgMod | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0010 | Support for two-stack programmers' model. |

All other values are reserved.

In Armv8-A and Armv8-R, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### Security, bits [7:4]

Security support.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Security | Meaning |
| --- | --- |
| 0b0000 | EL3, Monitor mode, and the SMC instruction not implemented. |
| 0b0001 | EL3, Monitor mode, the SMC instruction, and all the features described by Sec_frac == `0b0001` implemented. |
| 0b0010 | As for `0b0001`, and adds the ability to set the [NSACR](AArch32-nsacr.md).RFR bit. Not permitted in Armv8 as the [NSACR](AArch32-nsacr.md).RFR bit is **RES0**. |

All other values are reserved.

In Armv8, the permitted values are:

- `0b0001` when EL3 is implemented.
- `0b0000` when EL3 is not implemented.

In an implementation that includes EL3, if EL3 cannot use AArch32 but EL1 can use AArch32, then this field has the value `0b0001`.

Access to this field is **RO**.

#### ProgMod, bits [3:0]

Support for the standard programmers' model for ARMv4 and later. Model must support User, FIQ, IRQ, Supervisor, Abort, Undefined, and System modes.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ProgMod | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0001 | Supported. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0001, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = ID_PFR1();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = ID_PFR1();
elsif PSTATE.EL == EL3 then
    R(t) = ID_PFR1();
end;
```
