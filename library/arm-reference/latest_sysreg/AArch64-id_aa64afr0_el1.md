# ID_AA64AFR0_EL1 — AArch64 Auxiliary Feature Register 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64afr0_el1.html)

Provides information about the **IMPLEMENTATION DEFINED** features of the PE in AArch64 state.

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64AFR0_EL1 are **UNDEFINED**.

### Attributes

ID_AA64AFR0_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### Bits [63:32]

Reserved, **RES0**.

#### IMPLEMENTATION DEFINED, bits [31:28]

**IMPLEMENTATION DEFINED**.

#### IMPLEMENTATION DEFINED, bits [27:24]

**IMPLEMENTATION DEFINED**.

#### IMPLEMENTATION DEFINED, bits [23:20]

**IMPLEMENTATION DEFINED**.

#### IMPLEMENTATION DEFINED, bits [19:16]

**IMPLEMENTATION DEFINED**.

#### IMPLEMENTATION DEFINED, bits [15:12]

**IMPLEMENTATION DEFINED**.

#### IMPLEMENTATION DEFINED, bits [11:8]

**IMPLEMENTATION DEFINED**.

#### IMPLEMENTATION DEFINED, bits [7:4]

**IMPLEMENTATION DEFINED**.

#### IMPLEMENTATION DEFINED, bits [3:0]

**IMPLEMENTATION DEFINED**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64AFR0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0101, op2 = 0b100)`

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
    if EL2Enabled() && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64AFR0_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64AFR0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64AFR0_EL1();
end;
```
