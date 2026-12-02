# DCIMVAC — Data Cache line Invalidate by VA to PoC

[Archive index](../README.md) · [AArch32 system instructions](AArch32-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dcimvac.html)

Invalidate data or unified cache line by virtual address to PoC.

### Configuration

AArch32 System instruction DCIMVAC performs the same function as AArch64 System instruction [DC IVAC](AArch64-dc-ivac.md).

This instruction is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DCIMVAC are **UNDEFINED**.

### Attributes

DCIMVAC is a 32-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | VA |

#### VA, bits [31:0]

Virtual address to use. No alignment restrictions apply to this VA.

## Executing DCIMVAC

It is **IMPLEMENTATION DEFINED** whether, when this instruction is executed, it can generate a watchpoint. If this instruction can generate a watchpoint this is prioritized in the same way as other watchpoints.

Execution of this instruction might require an address translation from VA to PA, and that translation might fault. For more information, see 'AArch32 data cache maintenance instructions (DC*)'.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0111, CRm = 0b0110, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if !AArch32_CanTrapDC(CacheOp_Invalidate, CacheOpScope_PoC) then
        ExecuteAsNOP();
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TPCP == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TPC == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        if AArch32_TreatDCAsNOP(CacheOp_Invalidate, CacheOpScope_PoC) then
            ExecuteAsNOP();
        else
            AArch32_DC(R(t), CacheOp_Invalidate, CacheOpScope_PoC);
        end;
    end;
elsif PSTATE.EL == EL2 then
    if !AArch32_CanTrapDC(CacheOp_Invalidate, CacheOpScope_PoC) then
        ExecuteAsNOP();
    else
        if AArch32_TreatDCAsNOP(CacheOp_Invalidate, CacheOpScope_PoC) then
            ExecuteAsNOP();
        else
            AArch32_DC(R(t), CacheOp_Invalidate, CacheOpScope_PoC);
        end;
    end;
elsif PSTATE.EL == EL3 then
    if AArch32_TreatDCAsNOP(CacheOp_Invalidate, CacheOpScope_PoC) then
        ExecuteAsNOP();
    else
        AArch32_DC(R(t), CacheOp_Invalidate, CacheOpScope_PoC);
    end;
end;
```
