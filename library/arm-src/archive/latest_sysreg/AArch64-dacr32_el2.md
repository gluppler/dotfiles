# DACR32_EL2 — Domain Access Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dacr32_el2.html)

Allows access to the AArch32 [DACR](AArch32-dacr.md) register from AArch64 state only. Its value has no effect on execution in AArch64 state.

### Configuration

AArch64 System register DACR32_EL2 bits [31:0] are architecturally mapped to AArch32 System register [DACR[31:0]](AArch32-dacr.md).

This register is present only when FEAT_AA32EL1 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to DACR32_EL2 are **UNDEFINED**.

If EL2 is not implemented but EL3 is implemented, and EL1 is capable of using AArch32, then this register is not **RES0**.

### Attributes

DACR32_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:30]` | D15 |
| `[29:28]` | D14 |
| `[27:26]` | D13 |
| `[25:24]` | D12 |
| `[23:22]` | D11 |
| `[21:20]` | D10 |
| `[19:18]` | D9 |
| `[17:16]` | D8 |
| `[15:14]` | D7 |
| `[13:12]` | D6 |
| `[11:10]` | D5 |
| `[9:8]` | D4 |
| `[7:6]` | D3 |
| `[5:4]` | D2 |
| `[3:2]` | D1 |
| `[1:0]` | D0 |

#### Bits [63:32]

Reserved, **RES0**.

#### D<n>, bits [2n+1:2n], for n = 15 to 0

Domain n access permission, where n = 0 to 15. Permitted values are:

| D\<n\> | Meaning |
| --- | --- |
| 0b00 | No access. Any access to the domain generates a Domain fault. |
| 0b01 | Client. Accesses are checked against the permission bits in the translation tables. |
| 0b11 | Manager. Accesses are not checked against the permission bits in the translation tables. |

The value `0b10` is reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, DACR32_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0000, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = DACR32_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = DACR32_EL2();
end;
```

```asm
MSR DACR32_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0000, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    DACR32_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    DACR32_EL2() = X{64}(t);
end;
```
