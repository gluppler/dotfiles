# ALLINT — All Interrupt Mask Bit

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-allint.html)

Allows access to the all interrupt mask bit.

### Configuration

This register is present only when FEAT_NMI is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to ALLINT are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

ALLINT is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:14]` | RES0 |
| `[13]` | ALLINT |
| `[12:0]` | RES0 |

#### Bits [63:14]

Reserved, **RES0**.

#### ALLINT, bit [13]

All interrupt mask. An interrupt is controlled by PSTATE.ALLINT when all of the following apply:

- SCTLR_ELx.NMI is 1.
- The interrupt is targeted at ELx.
- Execution is at ELx.

| ALLINT | Meaning |
| --- | --- |
| 0b0 | This control does not cause any interrupts to be masked. |
| 0b1 | If SCTLR_ELx.NMI is 1 and execution is at ELx, an IRQ or FIQ interrupt that is targeted to ELx, with or without Superpriority, is masked. |

The value of this bit is set to the inverse value in the SCTLR_ELx.SPINTMASK field on taking an exception to ELx.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [12:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ALLINT
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0100, CRm = 0b0011, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_NMI) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    X{64}(t) = Zeros{50} :: PSTATE.ALLINT :: Zeros{13};
elsif PSTATE.EL == EL2 then
    X{64}(t) = Zeros{50} :: PSTATE.ALLINT :: Zeros{13};
elsif PSTATE.EL == EL3 then
    X{64}(t) = Zeros{50} :: PSTATE.ALLINT :: Zeros{13};
end;
```

```asm
MSR ALLINT, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0100, CRm = 0b0011, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_NMI) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsHCRXEL2Enabled() && HCRX_EL2().TALLINT == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        PSTATE.ALLINT = X{64}(t)[13];
    end;
elsif PSTATE.EL == EL2 then
    PSTATE.ALLINT = X{64}(t)[13];
elsif PSTATE.EL == EL3 then
    PSTATE.ALLINT = X{64}(t)[13];
end;
```

```asm
MSR ALLINT, #<imm>
```

Encoding: `(op0 = 0b00, op1 = 0b001, CRn = 0b0100, CRm = 0b000x, op2 = 0b000)`
