# TLBI PAALL — TLB Invalidate GPT Information by PA, All Entries, Local

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tlbi-paall.html)

Invalidates cached copies of GPT entries from TLBs. Details:

- The invalidation applies to TLB entries containing GPT information that relates to a physical address.
- The invalidation applies to all TLB entries containing GPT information.
- The invalidation affects only the TLBs for the PE executing the operation.

The full set of TLB maintenance instructions that invalidate cached GPT entries is: [TLBI PAALL](AArch64-tlbi-paall.md), [TLBI PAALLOS](AArch64-tlbi-paallos.md), [TLBI RPALOS](AArch64-tlbi-rpalos.md), and [TLBI RPAOS](AArch64-tlbi-rpaos.md).

These instructions have the same ordering, observability, and completion behavior as all other TLBI instructions.

### Configuration

This instruction is present only when FEAT_RME is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBI PAALL are **UNDEFINED**.

### Attributes

TLBI PAALL is a 64-bit System instruction.

## Field descriptions

This instruction has no applicable fields.

The value in the register specified by \<Xt\> is ignored.

## Executing TLBI PAALL

The Rt field should be set to `0b11111`. If the Rt field is not set to `0b11111`, it is **CONSTRAINED UNPREDICTABLE** whether:

- The instruction is **UNDEFINED**.
- The instruction behaves as if the Rt field is set to `0b11111`.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
TLBI PAALL{, <Xt>}
```

Encoding: `(op0 = 0b01, op1 = 0b110, CRn = 0b1000, CRm = 0b0111, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    AArch64_TLBI_PAALL(Broadcast_NSH);
end;
```
