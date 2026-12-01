# MECID_RL_A_EL3 — Realm PA space Alternate MECID for EL3 stage 1 translation regime

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mecid_rl_a_el3.html)

Alternate MECID for EL3 accesses to the Realm physical address space, translated by [TTBR0_EL3](AArch64-ttbr0_el3.md).

### Configuration

This register is present only when FEAT_MEC is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to MECID_RL_A_EL3 are **UNDEFINED**.

### Attributes

MECID_RL_A_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | MECID |

#### Bits [63:16]

Reserved, **RES0**.

#### MECID, bits [15:0]

If MECIDWidth is less than 16 bits, bits[15:MECIDWidth] are **RES0**.

> MECIDWidth is defined in [MECIDR_EL2](AArch64-mecidr_el2.md).MECIDWidthm1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MECID_RL_A_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b1010, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_MEC) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = MECID_RL_A_EL3();
end;
```

```asm
MSR MECID_RL_A_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b1010, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_MEC) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().MECID_RL_A_EL3 == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        MECID_RL_A_EL3() = X{64}(t);
    end;
end;
```
