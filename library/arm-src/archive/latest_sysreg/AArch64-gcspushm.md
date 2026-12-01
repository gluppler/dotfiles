# GCSPUSHM — Guarded Control Stack Push

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gcspushm.html)

Decrements the current GCS pointer register by the size of a GCS procedure return record and stores an entry to the Guarded Control Stack.

### Configuration

This instruction is present only when FEAT_GCS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GCSPUSHM are **UNDEFINED**.

### Attributes

GCSPUSHM is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | Input |

#### Input, bits [63:0]

Input value for GCS procedure return record.

## Executing GCSPUSHM

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
GCSPUSHM <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b011, CRn = 0b0111, CRm = 0b0111, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_GCS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if GCSCRE0_EL1().PUSHMEn == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif GCSEnabled(EL0) then
        GCSPUSHM(X{64}(t));
    end;
elsif PSTATE.EL == EL1 then
    if GCSCR_EL1().PUSHMEn == '0' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().nGCSPUSHM_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif GCSEnabled(EL1) then
        GCSPUSHM(X{64}(t));
    end;
elsif PSTATE.EL == EL2 then
    if GCSCR_EL2().PUSHMEn == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif GCSEnabled(EL2) then
        GCSPUSHM(X{64}(t));
    end;
elsif PSTATE.EL == EL3 then
    if GCSCR_EL3().PUSHMEn == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif GCSEnabled(EL3) then
        GCSPUSHM(X{64}(t));
    end;
end;
```
