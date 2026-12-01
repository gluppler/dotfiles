# OSLSR_EL1 — OS Lock Status Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-oslsr_el1.html)

Provides the status of the OS Lock.

### Configuration

AArch64 System register OSLSR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGOSLSR[31:0]](AArch32-dbgoslsr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to OSLSR_EL1 are **UNDEFINED**.

### Attributes

OSLSR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:4]` | RES0 |
| `[3]` | OSLM[1] |
| `[2]` | nTT |
| `[1]` | OSLK |
| `[0]` | OSLM[0] |

#### Bits [63:4]

Reserved, **RES0**.

#### OSLM, bits [3, 0]

OS Lock model implemented. Identifies the form of OS save and restore mechanism implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| OSLM | Meaning |
| --- | --- |
| 0b00 | OS Lock not implemented. |
| 0b10 | OS Lock implemented. |

All other values are reserved. In an Armv8 implementation the value `0b00` is not permitted.

The OSLM field is split as follows:

- OSLM[1] is OSLSR_EL1[3].
- OSLM[0] is OSLSR_EL1[0].

Access to this field is **RO**.

#### nTT, bit [2]

Not 32-bit access. This bit is always RAZ. It indicates that a 32-bit access is needed to write the key to the OS Lock Access Register.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### OSLK, bit [1]

OS Lock Status.

| OSLK | Meaning |
| --- | --- |
| 0b0 | OS Lock unlocked. |
| 0b1 | OS Lock locked. |

The OS Lock is locked and unlocked by writing to the OS Lock Access Register.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'1'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, OSLSR_EL1
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0001, CRm = 0b0001, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDOSA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().OSLSR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDOSA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDOSA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = OSLSR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TDOSA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = OSLSR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = OSLSR_EL1();
end;
```
