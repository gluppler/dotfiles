# GSB ACK — GIC Synchronization Barrier Interrupt Acknowledge

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gsb-ack.html)

GIC Synchronization Barrier Interrupt Acknowledge ensures completion of the effects of the GICR CDIA and GICR CDNMIA instructions and prevents loads, stores, and GIC instructions from executing part of their functionality before the GSB ACK.

See 'Interrupt ordering model and synchronization requirements' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

### Configuration

This instruction is present only when FEAT_GCIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GSB ACK are **UNDEFINED**.

### Attributes

GSB ACK is a 64-bit System instruction.

## Field descriptions

This instruction has no applicable fields.

The value in the register specified by \<Xt\> is ignored.

## Executing GSB ACK

The Rt field should be set to `0b11111`. If the Rt field is not set to `0b11111`, it is **CONSTRAINED UNPREDICTABLE** whether:

- The instruction is **UNDEFINED**.
- The instruction behaves as if the Rt field is set to `0b11111`.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
GSB ACK
```

Encoding: `(op0 = 0b01, op1 = 0b000, CRn = 0b1100, CRm = 0b0000, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().IMO == '1' && IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1' then
        Undefined();
    else
        AArch64_GSB(GICInstr_ACK);
    end;
elsif PSTATE.EL == EL2 then
    AArch64_GSB(GICInstr_ACK);
elsif PSTATE.EL == EL3 then
    AArch64_GSB(GICInstr_ACK);
end;
```
