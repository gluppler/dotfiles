# ICC_ASGI1R_EL1 — Interrupt Controller Alias Software Generated Interrupt Group 1 Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_asgi1r_el1.html)

Generates Group 1 SGIs for the Security state that is not the current Security state.

### Configuration

AArch64 System register ICC_ASGI1R_EL1 performs the same function as AArch32 System register [ICC_ASGI1R](AArch32-icc_asgi1r.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_ASGI1R_EL1 are **UNDEFINED**.

Under certain conditions a write to ICC_ASGI1R_EL1 can generate Group 0 interrupts, see 'Forwarding an SGI to a target PE' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

### Attributes

ICC_ASGI1R_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:56]` | RES0 |
| `[55:48]` | Aff3 |
| `[47:44]` | RS |
| `[43:41]` | RES0 |
| `[40]` | IRM |
| `[39:32]` | Aff2 |
| `[31:28]` | RES0 |
| `[27:24]` | INTID |
| `[23:16]` | Aff1 |
| `[15:0]` | TargetList |

#### Bits [63:56]

Reserved, **RES0**.

#### Aff3, bits [55:48]

The affinity 3 value of the affinity path of the cluster for which SGI interrupts will be generated.

If the IRM bit is 1, this field is **RES0**.

#### RS, bits [47:44]

RangeSelector

Controls which group of 16 values is represented by the TargetList field.

TargetList[n] represents aff0 value ((RS * 16) + n).

When [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).RSS==0, RS is **RES0**.

When [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).RSS==1 and [GICD_TYPER](ext-gicd_typer.md).RSS==0, writing this register with RS != 0 is a **CONSTRAINED UNPREDICTABLE** choice of:

- The write is ignored.
- The RS field is treated as 0.

#### Bits [43:41]

Reserved, **RES0**.

#### IRM, bit [40]

Interrupt Routing Mode. Determines how the generated interrupts are distributed to PEs. Possible values are:

| IRM | Meaning |
| --- | --- |
| 0b0 | Interrupts routed to the PEs specified by Aff3.Aff2.Aff1.<target list>. |
| 0b1 | Interrupts routed to all PEs in the system, excluding "self". |

#### Aff2, bits [39:32]

The affinity 2 value of the affinity path of the cluster for which SGI interrupts will be generated.

If the IRM bit is 1, this field is **RES0**.

#### Bits [31:28]

Reserved, **RES0**.

#### INTID, bits [27:24]

The INTID of the SGI.

#### Aff1, bits [23:16]

The affinity 1 value of the affinity path of the cluster for which SGI interrupts will be generated.

If the IRM bit is 1, this field is **RES0**.

#### TargetList, bits [15:0]

Target List. The set of PEs for which SGI interrupts will be generated. Each bit corresponds to the PE within a cluster with an Affinity 0 value equal to the bit number.

> If SRE is set only for EL3, software executing at EL3 might use the System register interface to generate SGIs. Therefore, the Distributor must always be able to receive and acknowledge Generate SGI packets received from CPU interface regardless of the ARE settings for a Security state. However, the Distributor might discard such packets.

If the IRM bit is 1, this field is **RES0**.

If a bit is 1 and the bit does not correspond to a valid target PE, the bit must be ignored by the Distributor. It is **IMPLEMENTATION DEFINED** whether, in such cases, a Distributor can signal a system error.

## Access Instructions

This register allows software executing in a Secure state to generate Non-secure Group 1 SGIs. It will also allow software executing in a Non-secure state to generate Secure Group 1 SGIs, if permitted by the settings of [GICR_NSACR](ext-gicr_nsacr.md) in the Redistributor corresponding to the target PE.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, Non-secure writes do not generate an interrupt for a target PE if not permitted by the [GICR_NSACR](ext-gicr_nsacr.md) register associated with the target PE. For more information, see 'Use of control registers for SGI forwarding'.

> Accesses at EL3 are treated as Secure regardless of the value of SCR_EL3.NS.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MSR ICC_ASGI1R_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1011, op2 = 0b110)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().[IRQ,FIQ] == '11' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) && (ICH_VCTLR_EL2().V3 == '0' || !EL2Enabled() || !(ICH_HCR_EL2().TC == '1' || HCR_EL2().FMO == '1' || HCR_EL2().IMO == '1')) then
        Undefined();
    elsif ICC_SRE_EL1().SRE == '0' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && ICH_HCR_EL2().TC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().FMO == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().IMO == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        ICC_ASGI1R_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        ICC_ASGI1R_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        ICC_ASGI1R_EL1() = X{64}(t);
    end;
end;
```
