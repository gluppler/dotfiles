# GCSCR_EL3 — Guarded Control Stack Control Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gcscr_el3.html)

Controls the Guarded Control Stack at EL3.

### Configuration

This register is present only when FEAT_GCS is implemented and EL3 is implemented. Otherwise, direct accesses to GCSCR_EL3 are **UNDEFINED**.

### Attributes

GCSCR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:10]` | RES0 |
| `[9]` | STREn |
| `[8]` | PUSHMEn |
| `[7]` | RES0 |
| `[6]` | EXLOCKEN |
| `[5]` | RVCHKEN |
| `[4:1]` | RES0 |
| `[0]` | PCRSEL |

#### Bits [63:10]

Reserved, **RES0**.

#### STREn, bit [9]

Execution of the following instructions are trapped:

- GCSSTR.
- GCSSTTR.

| STREn | Meaning |
| --- | --- |
| 0b0 | Execution of any of the specified instructions at EL3 cause a GCS exception. |
| 0b1 | This control does not cause any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### PUSHMEn, bit [8]

Trap GCSPUSHM instruction.

| PUSHMEn | Meaning |
| --- | --- |
| 0b0 | Execution of a GCSPUSHM instruction at EL3 causes a Trap exception. |
| 0b1 | This control does not cause any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bit [7]

Reserved, **RES0**.

#### EXLOCKEN, bit [6]

Exception state lock.

Prevents `MSR` instructions from writing to [ELR_EL3](AArch64-elr_el3.md) or [SPSR_EL3](AArch64-spsr_el3.md).

| EXLOCKEN | Meaning |
| --- | --- |
| 0b0 | EL3 exception state locking disabled. |
| 0b1 | EL3 exception state locking enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### RVCHKEN, bit [5]

Return value check enable.

| RVCHKEN | Meaning |
| --- | --- |
| 0b0 | Return value checking disabled at EL3. |
| 0b1 | Return value checking enabled at EL3. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [4:1]

Reserved, **RES0**.

#### PCRSEL, bit [0]

Guarded Control Stack procedure call return enable selection.

| PCRSEL | Meaning |
| --- | --- |
| 0b0 | Guarded Control Stack at EL3 is not PCR Selected. |
| 0b1 | Guarded Control Stack at EL3 is PCR Selected. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, GCSCR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0010, CRm = 0b0101, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_GCS) && HaveEL(EL3)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = GCSCR_EL3();
end;
```

```asm
MSR GCSCR_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0010, CRm = 0b0101, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_GCS) && HaveEL(EL3)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().GCSCR_EL3 == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        GCSCR_EL3() = X{64}(t);
    end;
end;
```
