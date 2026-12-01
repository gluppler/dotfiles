# TRCIT — Trace Instrumentation

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-trcit.html)

Generates an instrumentation packet in the trace.

### Configuration

This instruction is present only when FEAT_ITE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TRCIT are **UNDEFINED**.

### Attributes

TRCIT is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | VALUE |

#### VALUE, bits [63:0]

Value to be included in the Instrumentation packet.

## Executing TRCIT

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
TRCIT <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b011, CRn = 0b0111, CRm = 0b0010, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_ITE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    AArch64_TRCIT(X{64}(t));
elsif PSTATE.EL == EL1 then
    AArch64_TRCIT(X{64}(t));
elsif PSTATE.EL == EL2 then
    AArch64_TRCIT(X{64}(t));
elsif PSTATE.EL == EL3 then
    AArch64_TRCIT(X{64}(t));
end;
```
