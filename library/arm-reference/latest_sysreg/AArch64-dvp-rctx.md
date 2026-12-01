# DVP RCTX — Data Value Prediction Restriction by Context

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dvp-rctx.html)

Data Value Prediction Restriction by Context applies to all Data Value Prediction Resources that predict execution based on information gathered within the target execution context or contexts.

> The prediction of the PSTATE.{N,Z,C,V} values is not considered a data value for this purpose.

Data value predictions determined by the actions of code in the target execution context or contexts appearing in program order before the instruction cannot exploitatively control speculative execution occurring after the instruction is complete and synchronized.

This instruction is guaranteed to be complete following a DSB that covers both read and write behavior on the same PE as executed the original restriction instruction, and a subsequent context synchronization event is required to ensure that the effect of the completion of the instructions is synchronized to the current execution.

> This instruction does not require the invalidation of prediction structures so long as the behavior described for completion of this instruction is met by the implementation.
>
> On some implementations the instruction is likely to take a significant number of cycles to execute. This instruction is expected to be used very rarely, such as on the roll-over of an ASID or VMID, but should not be used on every context switch.

### Configuration

This instruction is present only when FEAT_SPECRES is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to DVP RCTX are **UNDEFINED**.

### Attributes

DVP RCTX is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:49]` | RES0 |
| `[48]` | GVMID |
| `[47:32]` | VMID |
| `[31:28]` | RES0 |
| `[27]` | NSE |
| `[26]` | NS |
| `[25:24]` | EL |
| `[23:17]` | RES0 |
| `[16]` | GASID |
| `[15:0]` | ASID |

#### Bits [63:49]

Reserved, **RES0**.

#### GVMID, bit [48]

Execution of this instruction applies to all VMIDs or a specified VMID.

| GVMID | Meaning |
| --- | --- |
| 0b0 | Applies to specified VMID for an EL0 or EL1 target execution context. |
| 0b1 | Applies to all VMIDs for an EL0 or EL1 target execution context. |

For target execution contexts other than EL0 or EL1, this field is **RES0**.

If the instruction is executed at EL0 or EL1, then this field has an Effective value of 0.

If EL2 is not implemented or not enabled for the target Security state, this field is **RES0**.

#### VMID, bits [47:32]

Only applies when bit[48] is 0 and the target execution context is either:

- EL1.
- EL0 when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.

Otherwise this field is **RES0**.

When the instruction is executed at EL1, this field is treated as the current VMID.

When the instruction is executed at EL0 and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, this field is treated as the current VMID.

When the instruction is executed at EL0 and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this field is ignored.

If EL2 is not implemented or not enabled for the target Security state, this field is **RES0**.

If the implementation supports 16 bits of VMID, then the upper 8 bits of the VMID must be written to 0 by software when the context being affected only uses 8 bits.

#### Bits [31:28]

Reserved, **RES0**.

#### NSE, bit [27] when FEAT_RME is implemented

Together with the NS field, selects the Security state.

For a description of the values derived by evaluating NS and NSE together, see DVP_RCTX.NS.

#### Otherwise

Reserved, **RES0**.

#### NS, bit [26] when FEAT_RME is implemented

Together with the NSE field, selects the Security state.

| NSE | NS | Meaning |
| --- | --- | --- |
| `0b0` | `0b0` | When Secure state is implemented, Secure. Otherwise reserved. |
| `0b0` | `0b1` | Non-secure. |
| `0b1` | `0b0` | Root. |
| `0b1` | `0b1` | Realm. |

Some Effective values are determined by the current Security state:

- When executed in Secure state, the Effective value of NSE is 0.
- When executed in Non-secure state, the Effective value of {NSE, NS} is {0, 1}.
- When executed in Realm state, the Effective value of {NSE, NS} is {1, 1}.

This instruction is treated as a NOP when executed at EL3 and either:

- DVP_RCTX.{NSE, NS} selects a reserved value.
- DVP_RCTX.{NSE, NS} == {1, 0} and DVP_RCTX.EL has a value other than `0b11`.

#### Otherwise

Security State.

| NS | Meaning |
| --- | --- |
| 0b0 | Secure state. |
| 0b1 | Non-secure state. |

When executed in Non-secure state, the Effective value of NS is 1.

#### EL, bits [25:24]

Exception Level. Indicates the Exception level of the target execution context.

| EL | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | EL0. |  |
| 0b01 | EL1 |  |
| 0b10 | EL2 | When FEAT_EL2 is implemented |
| 0b11 | EL3 | When FEAT_EL3 is implemented |

If the instruction is executed at an Exception level lower than the specified level, or is specified to apply to a combination of Exception level and Security state that is not implemented, this instruction is treated as a NOP.

#### Bits [23:17]

Reserved, **RES0**.

#### GASID, bit [16]

Execution of this instruction applies to all ASIDs or a specified ASID.

| GASID | Meaning |
| --- | --- |
| 0b0 | Applies to specified ASID for an EL0 target execution context. |
| 0b1 | Applies to all ASIDs for an EL0 target execution context. |

For target execution contexts other than EL0, this field is **RES0**.

If the instruction is executed at EL0, this field has an Effective value of 0.

#### ASID, bits [15:0]

Only applies for an EL0 target execution context and when bit[16] is 0.

Otherwise this field is **RES0**.

When the instruction is executed at EL0, this field is treated as the current ASID.

If the implementation supports 16 bits of ASID, then the upper 8 bits of the ASID must be written to 0 by software when the context being affected only uses 8 bits.

## Executing DVP RCTX

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
DVP RCTX, <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b011, CRn = 0b0111, CRm = 0b0011, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_SPECRES) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif EffectivelyAtEL0NotInHost() then
    if SCTLR_EL1().EnRCTX == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().DVPRCTX == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_RestrictPrediction(X{64}(t), RestrictType_DataValue);
    end;
elsif EffectivelyAtEL0InHost() then
    if SCTLR_EL2().EnRCTX == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_RestrictPrediction(X{64}(t), RestrictType_DataValue);
    end;
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().DVPRCTX == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_RestrictPrediction(X{64}(t), RestrictType_DataValue);
    end;
elsif PSTATE.EL == EL2 then
    AArch64_RestrictPrediction(X{64}(t), RestrictType_DataValue);
elsif PSTATE.EL == EL3 then
    AArch64_RestrictPrediction(X{64}(t), RestrictType_DataValue);
end;
```
