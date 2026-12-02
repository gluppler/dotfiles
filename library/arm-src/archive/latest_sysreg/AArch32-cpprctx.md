# CPPRCTX — Cache Prefetch Prediction Restriction by Context

[Archive index](../README.md) · [AArch32 system instructions](AArch32-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-cpprctx.html)

Cache Prefetch Prediction Restriction by Context applies to all Cache Allocation Resources that predict cache allocations based on information gathered within the target execution context or contexts.

The actions of code in the target execution context or contexts appearing in program order before the instruction cannot exploitatively control cache prefetch predictions occurring after the instruction is complete and synchronized.

This instruction applies to all:

- Instruction caches.
- Data caches.
- TLB prefetching hardware used by the executing PE that applies to the supplied context or contexts.

This instruction is guaranteed to be complete following a DSB that covers both read and write behavior on the same PE as executed the original restriction instruction, and a subsequent context synchronization event is required to ensure that the effect of the completion of the instructions is synchronized to the current execution.

> This instruction does not require the invalidation of Cache Allocation Resources so long as the behavior described for completion of this instruction is met by the implementation.
>
> On some implementations the instruction is likely to take a significant number of cycles to execute. This instruction is expected to be used very rarely, such as on the roll-over of an ASID or VMID, but should not be used on every context switch.

### Configuration

This instruction is present only when FEAT_AA32 is implemented and FEAT_SPECRES is implemented. Otherwise, direct accesses to CPPRCTX are **UNDEFINED**.

### Attributes

CPPRCTX is a 32-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | RES0 |
| `[27]` | GVMID |
| `[26]` | NS |
| `[25:24]` | EL |
| `[23:16]` | VMID |
| `[15:9]` | RES0 |
| `[8]` | GASID |
| `[7:0]` | ASID |

#### Bits [31:28]

Reserved, **RES0**.

#### GVMID, bit [27]

Execution of this instruction applies to all VMIDs or a specified VMID.

| GVMID | Meaning |
| --- | --- |
| 0b0 | Applies to specified VMID for an EL0 or EL1 target execution context. |
| 0b1 | Applies to all VMIDs for an EL0 or EL1 target execution context. |

For target execution contexts other than EL0 or EL1, this field is **RES0**.

If the instruction is executed at EL0 or EL1, then this field has an Effective value of 0.

If EL2 is not implemented or not enabled for the target Security state, this field is **RES0**.

#### NS, bit [26]

Security State.

| NS | Meaning |
| --- | --- |
| 0b0 | Secure state. |
| 0b1 | Non-secure state. |

If the instruction is executed in Non-secure state, this field is treated as 1.

#### EL, bits [25:24]

Exception Level. Indicates the Exception level of the target execution context.

| EL | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | EL0. |  |
| 0b01 | EL1 |  |
| 0b10 | EL2 | When FEAT_EL2 is implemented |
| 0b11 | EL3 | When FEAT_EL3 is implemented |

If the instruction is executed at an Exception level lower than the specified level, or is specified to apply to a combination of Exception level and Security state that is not implemented, this instruction is treated as a NOP.

#### VMID, bits [23:16]

Only applies when bit[27] is 0 and the target execution context is either:

- EL1.
- EL0 when EL2 is using AArch32 or the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.

Otherwise this field is **RES0**.

When the instruction is executed at EL1, this field is treated as the current VMID.

When the instruction is executed at EL0, this field is treated as the current VMID if any of the following are true:

- EL2 is using AArch32.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.

When the instruction is executed at EL0 and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this field is ignored.

If EL2 is not implemented or not enabled for the target Security state, this field is **RES0**.

#### Bits [15:9]

Reserved, **RES0**.

#### GASID, bit [8]

Execution of this instruction applies to all ASIDs or a specified ASID.

| GASID | Meaning |
| --- | --- |
| 0b0 | Applies to specified ASID for an EL0 target execution context. |
| 0b1 | Applies to all ASIDs for an EL0 target execution context. |

For target execution contexts other than EL0, this field is **RES0**.

If the instruction is executed at EL0, this field has an Effective value of 0.

#### ASID, bits [7:0]

Only applies for an EL0 target execution context and when bit[8] is 0.

Otherwise, this field is **RES0**.

When the instruction is executed at EL0, this field is treated as the current ASID.

## Executing CPPRCTX

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0111, CRm = 0b0011, opc2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_AA32) && IsFeatureImplemented(FEAT_SPECRES)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && SCTLR_EL1().EnRCTX == '0' then
        AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
    elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && SCTLR().EnRCTX == '0' then
        if EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && HCR_EL2().TGE == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HCR().TGE == '1' then
            AArch32_TakeHypTrapException(0x00);
        else
            Undefined();
        end;
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && EffectivelyAtEL0NotInHost() && HSTR_EL2().T7 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HSTR().T7 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1)) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().CPPRCTX == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EffectivelyAtEL0InHost() && SCTLR_EL2().EnRCTX == '0' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    else
        AArch32_RestrictPrediction(R(t), RestrictType_CachePrefetch);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        AArch32_RestrictPrediction(R(t), RestrictType_CachePrefetch);
    end;
elsif PSTATE.EL == EL2 then
    AArch32_RestrictPrediction(R(t), RestrictType_CachePrefetch);
elsif PSTATE.EL == EL3 then
    AArch32_RestrictPrediction(R(t), RestrictType_CachePrefetch);
end;
```
