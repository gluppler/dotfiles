# DC ZVA — Data Cache Zero by VA

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dc-zva.html)

Zero data cache by address. Zeroes a naturally aligned block of N bytes, where the size of N is identified in [DCZID_EL0](AArch64-dczid_el0.md).

This instruction might have the poison-atomic property for **IMPLEMENTATION DEFINED** regions of physical memory.

### Configuration

This instruction is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DC ZVA are **UNDEFINED**.

### Attributes

DC ZVA is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | VA |

#### VA, bits [63:0]

Virtual address to use. There is no alignment restriction on the address within the block of N bytes that is used.

## Executing DC ZVA

When this instruction is executed, it can generate memory faults or watchpoints which are prioritized in the same way as other memory-related faults or watchpoints. If a synchronous Data Abort fault or a watchpoint is generated, the CM bit in the ESR_ELx.ISS field is set to 0.

If the memory region being zeroed is any type of Device memory that does not support unaligned accesses, this instruction generates an Alignment fault which is prioritized in the same way as other Alignment faults that are determined by the memory type.

This instruction applies to Normal memory regardless of cacheability attributes.

This instruction behaves as a set of Stores to each byte within the block being accessed, and so it:

- Generates a Permission fault if the translation system does not permit writes to the locations.
- Requires the same considerations for ordering and the management of coherency as any other store instructions.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
DC ZVA, <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b011, CRn = 0b0111, CRm = 0b0100, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif EffectivelyAtEL0NotInHost() then
    if SCTLR_EL1().DZE == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && HCR_EL2().TDZ == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().DCZVA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_MemZero(X{64}(t), CacheType_Data);
    end;
elsif EffectivelyAtEL0InHost() then
    if SCTLR_EL2().DZE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_MemZero(X{64}(t), CacheType_Data);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TDZ == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().DCZVA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_MemZero(X{64}(t), CacheType_Data);
    end;
elsif PSTATE.EL == EL2 then
    AArch64_MemZero(X{64}(t), CacheType_Data);
elsif PSTATE.EL == EL3 then
    AArch64_MemZero(X{64}(t), CacheType_Data);
end;
```
