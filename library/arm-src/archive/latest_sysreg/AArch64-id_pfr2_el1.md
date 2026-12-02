# ID_PFR2_EL1 — AArch32 Processor Feature Register 2

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_pfr2_el1.html)

Gives information about the AArch32 programmers' model.

Must be interpreted with [ID_PFR0_EL1](AArch64-id_pfr0_el1.md) and [ID_PFR1_EL1](AArch64-id_pfr1_el1.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register ID_PFR2_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ID_PFR2[31:0]](AArch32-id_pfr2.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_PFR2_EL1 are **UNDEFINED**.

> Prior to the introduction of the features described by this register, this register was unnamed and reserved, **RES0** from EL1, EL2, and EL3.

### Attributes

ID_PFR2_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:12]` | RES0 |
| `[11:8]` | RAS_frac |
| `[7:4]` | SSBS |
| `[3:0]` | CSV3 |

#### Bits [63:12]

Reserved, **RES0**.

#### RAS_frac, bits [11:8]

RAS Extension fractional field.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RAS_frac | Meaning |
| --- | --- |
| 0b0000 | If [ID_PFR0_EL1](AArch64-id_pfr0_el1.md).RAS == `0b0001`, Support for the Reliability, Availability, and Serviceability Extension is implemented. |
| 0b0001 | If [ID_PFR0_EL1](AArch64-id_pfr0_el1.md).RAS == `0b0001`, as `0b0000` and adds support for additional ERXMISC\<m\> System registers.<br>Error records accessed through System registers conform to RAS System Architecture v1.1, which includes simplifications to [ERR\<n\>STATUS](ext-errnstatus.md) and support for the optional RAS Timestamp Extension. |

All other values are reserved.

FEAT_RAS implements the functionality identified by the value `0b0000`.

When [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is zero, this field is permitted to have the value `0b0000`, regardless of whether FEAT_RASv1p1 is implemented.

When [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is nonzero, FEAT_RASv1p1 implements the functionality identified by the value `0b0001`.

This field is valid only if [ID_PFR0_EL1](AArch64-id_pfr0_el1.md).RAS == `0b0001`.

Access to this field is **RO**.

#### SSBS, bits [7:4]

Speculative Store Bypassing controls in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SSBS | Meaning |
| --- | --- |
| 0b0000 | AArch32 provides no mechanism to control the use of Speculative Store Bypassing. |
| 0b0001 | AArch32 provides the PSTATE.SSBS mechanism to mark regions that are Speculative Store Bypass Safe. |

In Armv8.0, the permitted values are `0b0000` and `0b0001`.

From Armv8.5, the only permitted value is `0b0001`.

All other values are reserved.

Access to this field is **RO**.

#### CSV3, bits [3:0]

Speculative use of faulting data.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CSV3 | Meaning |
| --- | --- |
| 0b0000 | This PE does not disclose whether data loaded under speculation with a permission or domain fault can be used to form an address or generate condition codes or SVE predicate values to be used by other instructions in the speculative sequence. |
| 0b0001 | Data loaded under speculation with a permission or domain fault cannot be used to form an address, generate condition codes, or generate SVE predicate values to be used by other instructions in the speculative sequence. The execution timing of any other instructions in the speculative sequence is not a function of the data loaded under speculation. |

All other values are reserved.

FEAT_CSV3 implements the functionality identified by the value `0b0001`.

In Armv8.0, the permitted values are `0b0000` and `0b0001`.

From Armv8.5, the only permitted value is `0b0001`.

If FEAT_E0PD is implemented, FEAT_CSV3 must be implemented.

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63:0]` | UNKNOWN |

#### Bits [63:0]

Reserved, **UNKNOWN**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_PFR2_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0011, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    UnimplementedIDRegister();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_IDST) then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_PFR2_EL1()) || ImpDefBool("ID_PFR2_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_PFR2_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_PFR2_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_PFR2_EL1();
end;
```
