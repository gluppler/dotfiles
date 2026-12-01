# SPSel — Stack Pointer Select

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-spsel.html)

Allows the Stack Pointer to be selected between [SP_EL0](AArch64-sp_el0.md) and SP_ELx.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to SPSel are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

SPSel is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:1]` | RES0 |
| `[0]` | SP |

#### Bits [63:1]

Reserved, **RES0**.

#### SP, bit [0]

Stack pointer to use. Possible values of this bit are:

| SP | Meaning |
| --- | --- |
| 0b0 | Use [SP_EL0](AArch64-sp_el0.md) at all Exception levels. |
| 0b1 | Use SP_ELx for Exception level ELx.<br>When FEAT_NMI is implemented and SCTLR_ELx.SPINTMASK is 1, if execution is at ELx, an IRQ or FIQ interrupt that is targeted to ELx is masked regardless of any indication of Superpriority. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SPSel
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0100, CRm = 0b0010, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    X{64}(t) = Zeros{63} :: PSTATE.SP;
elsif PSTATE.EL == EL2 then
    X{64}(t) = Zeros{63} :: PSTATE.SP;
elsif PSTATE.EL == EL3 then
    X{64}(t) = Zeros{63} :: PSTATE.SP;
end;
```

```asm
MSR SPSel, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0100, CRm = 0b0010, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    PSTATE.SP = X{64}(t)[0];
elsif PSTATE.EL == EL2 then
    PSTATE.SP = X{64}(t)[0];
elsif PSTATE.EL == EL3 then
    PSTATE.SP = X{64}(t)[0];
end;
```

```asm
MSR SPSel, #<imm>
```

Encoding: `(op0 = 0b00, op1 = 0b000, CRn = 0b0100, op2 = 0b101)`
