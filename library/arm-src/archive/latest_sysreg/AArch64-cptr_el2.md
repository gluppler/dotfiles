# CPTR_EL2 — Architectural Feature Trap Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-cptr_el2.html)

Controls trapping to EL2 of accesses to [CPACR](AArch32-cpacr.md), [CPACR_EL1](AArch64-cpacr_el1.md), trace, Activity Monitor, SME, Streaming SVE, SVE, and Advanced SIMD and floating-point functionality.

### Configuration

AArch64 System register CPTR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [HCPTR[31:0]](AArch32-hcptr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CPTR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

CPTR_EL2 is a 64-bit register.

## Field descriptions

### E2H1 variant when EffectiveHCR_EL2_E2H() == '1':

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | TCPAC |
| `[30]` | TAM |
| `[29]` | E0POE |
| `[28]` | TTA |
| `[27:26]` | RES0 |
| `[25:24]` | SMEN |
| `[23:22]` | RES0 |
| `[21:20]` | FPEN |
| `[19:18]` | RES0 |
| `[17:16]` | ZEN |
| `[15:0]` | RES0 |

#### Bits [63:32]

Reserved, **RES0**.

#### TCPAC, bit [31]

In AArch64 state, traps accesses to [CPACR_EL1](AArch64-cpacr_el1.md) from EL1 to EL2, when EL2 is enabled in the current Security state. The exception is reported using EC syndrome value `0x18`.

In AArch32 state, traps accesses to [CPACR](AArch32-cpacr.md) from EL1 to EL2, when EL2 is enabled in the current Security state. The exception is reported using EC syndrome value `0x03`.

| TCPAC | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 accesses to [CPACR_EL1](AArch64-cpacr_el1.md) and [CPACR](AArch32-cpacr.md) are trapped to EL2, when EL2 is enabled in the current Security state. |

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, this control does not cause any instructions to be trapped.

> [CPACR_EL1](AArch64-cpacr_el1.md) and [CPACR](AArch32-cpacr.md) are not accessible at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - CPTRMASK_EL2.TCPAC == '1'.

#### TAM, bit [30] when FEAT_AMUv1 is implemented

Trap Activity Monitor access. Traps EL1 and EL0 accesses to all Activity Monitors System registers to EL2, as follows:

- In AArch64 state, accesses to the following registers are trapped to EL2, reported using EC syndrome value `0x18`:
  - [AMUSERENR_EL0](AArch64-amuserenr_el0.md), [AMCFGR_EL0](AArch64-amcfgr_el0.md), [AMCGCR_EL0](AArch64-amcgcr_el0.md), [AMCNTENCLR0_EL0](AArch64-amcntenclr0_el0.md), [AMCNTENCLR1_EL0](AArch64-amcntenclr1_el0.md), [AMCNTENSET0_EL0](AArch64-amcntenset0_el0.md), [AMCNTENSET1_EL0](AArch64-amcntenset1_el0.md), [AMCR_EL0](AArch64-amcr_el0.md), [AMEVCNTR0\<n\>_EL0](AArch64-amevcntr0n_el0.md), [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md), [AMEVTYPER0\<n\>_EL0](AArch64-amevtyper0n_el0.md), and [AMEVTYPER1\<n\>_EL0](AArch64-amevtyper1n_el0.md).
- In AArch32 state, MRC or MCR accesses to the following registers are trapped to EL2 and reported using EC syndrome value `0x03`:
  - [AMUSERENR](AArch32-amuserenr.md), [AMCFGR](AArch32-amcfgr.md), [AMCGCR](AArch32-amcgcr.md), [AMCNTENCLR0](AArch32-amcntenclr0.md), [AMCNTENCLR1](AArch32-amcntenclr1.md), [AMCNTENSET0](AArch32-amcntenset0.md), [AMCNTENSET1](AArch32-amcntenset1.md), [AMCR](AArch32-amcr.md), [AMEVTYPER0\<n\>](AArch32-amevtyper0n.md), and [AMEVTYPER1\<n\>](AArch32-amevtyper1n.md).
- In AArch32 state, MRRC or MCRR accesses to [AMEVCNTR0\<n\>](AArch32-amevcntr0n.md) and [AMEVCNTR1\<n\>](AArch32-amevcntr1n.md), are trapped to EL2, reported using EC syndrome value `0x04`.

| TAM | Meaning |
| --- | --- |
| 0b0 | Accesses from EL1 and EL0 to Activity Monitors System registers are not trapped. |
| 0b1 | Accesses from EL1 and EL0 to Activity Monitors System registers are trapped to EL2, when EL2 is enabled in the current Security state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - CPTRMASK_EL2.TAM == '1'.

#### Otherwise

Reserved, **RES0**.

#### E0POE, bit [29] when FEAT_S1POE is implemented

Enable access to [POR_EL0](AArch64-por_el0.md).

Traps EL0 accesses to [POR_EL0](AArch64-por_el0.md) to EL2, from AArch64 state only. The exception is reported using EC syndrome value `0x18`.

| E0POE | Meaning |
| --- | --- |
| 0b0 | This control causes EL0 access to [POR_EL0](AArch64-por_el0.md) to be trapped. |
| 0b1 | This control does not cause any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - CPTRMASK_EL2.E0POE == '1'.

#### Otherwise

Reserved, **RES0**.

#### TTA, bit [28] (E2H1 variant) when System register access to the trace unit registers is implemented

Traps System register accesses to all implemented trace System registers from both Execution states to EL2, when EL2 is enabled in the current Security state, as follows:

- In AArch64 state, accesses to trace System registers with op0=2, op1=1, and CRn<`0b1000` are trapped to EL2, reported using EC syndrome value `0x18`.
- In AArch32 state, MRC or MCR accesses to trace System registers with cpnum=14, opc1=1, and CRn<`0b1000` are trapped to EL2, reported using EC syndrome value `0x05`.

| TTA | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Any attempt at EL0, EL1 or EL2, to execute a System register access to an implemented trace System register is trapped to EL2, when EL2 is enabled in the current Security state, unless [HCR_EL2](AArch64-hcr_el2.md).TGE is 0 and it is trapped by [CPACR](AArch32-cpacr.md).TRCDIS or [CPACR_EL1](AArch64-cpacr_el1.md).TTA.<br>When [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, any attempt at EL0 or EL2 to execute a System register access to an implemented trace System register is trapped to EL2, when EL2 is enabled in the current Security state. |

> The ETMv4 architecture and ETE do not permit EL0 to access the trace System registers. If the trace unit implements FEAT_ETMv4 or ETE, EL0 accesses to the trace System registers are **UNDEFINED**, and any resulting exception is higher priority than an exception that would be generated because the value of this field is 1.
>
> EL2 does not provide traps on trace register accesses through the optional Memory-mapped interface.

System register accesses to the trace System registers can have side-effects. When a System register access is trapped, any side-effects that are normally associated with the access do not occur before the exception is taken.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - CPTRMASK_EL2.TTA == '1'.

#### Otherwise

Reserved, **RES0**.

#### Bits [27:26]

Reserved, **RES0**.

#### SMEN, bits [25:24] when FEAT_SME is implemented

Traps execution at EL2, EL1, and EL0 of SME instructions, SVE instructions when FEAT_SVE is not implemented or the PE is in Streaming SVE mode, and instructions that directly access the [SVCR](AArch64-svcr.md), [SMCR_EL1](AArch64-smcr_el1.md), or [SMCR_EL2](AArch64-smcr_el2.md) System registers to EL2, when EL2 is enabled in the current Security state.

When instructions that directly access the [SVCR](AArch64-svcr.md) System register are trapped with reference to this control, the `MSR SVCRSM`, `MSR SVCRZA`, and `MSR SVCRSMZA` instructions are also trapped.

The exception is reported using EC syndrome value `0x1D`, with an ISS code of `0x0000000`.

This field does not affect whether Streaming SVE or SME register values are valid.

A trap taken as a result of CPTR_EL2.SMEN has precedence over a trap taken as a result of CPTR_EL2.FPEN.

| SMEN | Meaning |
| --- | --- |
| 0b00 | This control causes execution of these instructions at EL2, EL1, and EL0 to be trapped. |
| 0b01 | When [HCR_EL2](AArch64-hcr_el2.md).TGE is 0, this control does not cause execution of any instructions to be trapped.<br>When [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, this control causes execution of these instructions at EL0 to be trapped, but does not cause execution of any instructions at EL2 to be trapped. |
| 0b10 | This control causes execution of these instructions at EL2, EL1, and EL0 to be trapped. |
| 0b11 | This control does not cause execution of any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - CPTRMASK_EL2.SMEN == '1'.

#### Otherwise

Reserved, **RES0**.

#### Bits [23:22]

Reserved, **RES0**.

#### FPEN, bits [21:20]

Traps execution at EL2, EL1, and EL0 of instructions that access the Advanced SIMD and floating-point registers from both Execution states to EL2, when EL2 is enabled in the current Security state. The exception is reported using EC syndrome value `0x07`.

Traps execution at EL2, EL1, and EL0 of SME and SVE instructions to EL2, when EL2 is enabled in the current Security state. The exception is reported using EC syndrome value `0x07`.

When FEAT_FPMR is implemented, traps execution at EL2, EL1, and EL0 of instructions that access [FPMR](AArch64-fpmr.md) to EL2, when EL2 is enabled in the current Security state. The exception is reported using EC syndrome value `0x07`

A trap taken as a result of CPTR_EL2.SMEN has precedence over a trap taken as a result of CPTR_EL2.FPEN.

A trap taken as a result of CPTR_EL2.ZEN has precedence over a trap taken as a result of CPTR_EL2.FPEN.

| FPEN | Meaning |
| --- | --- |
| 0b00 | This control causes execution of these instructions at EL2, EL1, and EL0 to be trapped. |
| 0b01 | When [HCR_EL2](AArch64-hcr_el2.md).TGE is 0, this control does not cause execution of any instructions to be trapped.<br>When [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, this control causes execution of these instructions at EL0 to be trapped, but does not cause execution of any instructions at EL2 to be trapped. |
| 0b10 | This control causes execution of these instructions at EL2, EL1, and EL0 to be trapped. |
| 0b11 | This control does not cause execution of any instructions to be trapped. |

Writes to [MVFR0](AArch32-mvfr0.md), [MVFR1](AArch32-mvfr1.md), and [MVFR2](AArch32-mvfr2.md) from EL1 or higher are **CONSTRAINED UNPREDICTABLE** and whether these accesses can be trapped by this control depends on implemented **CONSTRAINED UNPREDICTABLE** behavior.

> - Attempts to write to the [FPSID](AArch32-fpsid.md) count as use of the registers for accesses from EL1 or higher.
> - Accesses from EL0 to [FPSID](AArch32-fpsid.md), [MVFR0](AArch32-mvfr0.md), [MVFR1](AArch32-mvfr1.md), [MVFR2](AArch32-mvfr2.md), and [FPEXC](AArch32-fpexc.md) are **UNDEFINED**, and any resulting exception is higher priority than an exception that would be generated because the value of CPTR_EL2.FPEN is not `0b11`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - CPTRMASK_EL2.FPEN == '1'.

#### Bits [19:18]

Reserved, **RES0**.

#### ZEN, bits [17:16] when FEAT_SVE is implemented

Traps execution at EL2, EL1, and EL0 of SVE instructions when the PE is not in Streaming SVE mode, and instructions that directly access the [ZCR_EL1](AArch64-zcr_el1.md) or [ZCR_EL2](AArch64-zcr_el2.md) System registers to EL2, when EL2 is enabled in the current Security state.

The exception is reported using EC syndrome value `0x19`.

A trap taken as a result of CPTR_EL2.ZEN has precedence over a trap taken as a result of CPTR_EL2.FPEN.

| ZEN | Meaning |
| --- | --- |
| 0b00 | This control causes execution of these instructions at EL2, EL1, and EL0 to be trapped. |
| 0b01 | When [HCR_EL2](AArch64-hcr_el2.md).TGE is 0, this control does not cause execution of any instructions to be trapped.<br>When [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, this control causes execution of these instructions at EL0 to be trapped, but does not cause execution of any instructions at EL2 to be trapped. |
| 0b10 | This control causes execution of these instructions at EL2, EL1, and EL0 to be trapped. |
| 0b11 | This control does not cause execution of any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - CPTRMASK_EL2.ZEN == '1'.

#### Otherwise

Reserved, **RES0**.

#### Bits [15:0]

Reserved, **RES0**.

### E2H0 variant otherwise:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | TCPAC |
| `[30]` | TAM |
| `[29:21]` | RES0 |
| `[20]` | TTA |
| `[19:14]` | RES0 |
| `[13]` | RES1 |
| `[12]` | TSM |
| `[11]` | RES0 |
| `[10]` | TFP |
| `[9]` | RES1 |
| `[8]` | TZ |
| `[7:0]` | RES1 |

This format applies in all Armv8.0 implementations.

#### Bits [63:32]

Reserved, **RES0**.

#### TCPAC, bit [31]

In AArch64 state, traps accesses to [CPACR_EL1](AArch64-cpacr_el1.md) from EL1 to EL2, when EL2 is enabled in the current Security state. The exception is reported using EC syndrome value `0x18`.

In AArch32 state, traps accesses to [CPACR](AArch32-cpacr.md) from EL1 to EL2, when EL2 is enabled in the current Security state. The exception is reported using EC syndrome value `0x03`.

| TCPAC | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 accesses to the following registers are trapped to EL2, when EL2 is enabled in the current Security state:<br>• [CPACR_EL1](AArch64-cpacr_el1.md).<br>• [CPACR](AArch32-cpacr.md). |

When [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, this control does not cause any instructions to be trapped.

> [CPACR_EL1](AArch64-cpacr_el1.md) and [CPACR](AArch32-cpacr.md) are not accessible at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### TAM, bit [30] when FEAT_AMUv1 is implemented

Trap Activity Monitor access. Traps EL1 and EL0 accesses to all Activity Monitors System registers to EL2, as follows:

- In AArch64 state, accesses to the following registers are trapped to EL2, reported using EC syndrome value `0x18`:
  - [AMUSERENR_EL0](AArch64-amuserenr_el0.md), [AMCFGR_EL0](AArch64-amcfgr_el0.md), [AMCGCR_EL0](AArch64-amcgcr_el0.md), [AMCNTENCLR0_EL0](AArch64-amcntenclr0_el0.md), [AMCNTENCLR1_EL0](AArch64-amcntenclr1_el0.md), [AMCNTENSET0_EL0](AArch64-amcntenset0_el0.md), [AMCNTENSET1_EL0](AArch64-amcntenset1_el0.md), [AMCR_EL0](AArch64-amcr_el0.md), [AMEVCNTR0\<n\>_EL0](AArch64-amevcntr0n_el0.md), [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md), [AMEVTYPER0\<n\>_EL0](AArch64-amevtyper0n_el0.md), and [AMEVTYPER1\<n\>_EL0](AArch64-amevtyper1n_el0.md).
- In AArch32 state, MCR or MRC accesses to the following registers are trapped to EL2 and reported using EC syndrome value `0x03`:
  - [AMUSERENR](AArch32-amuserenr.md), [AMCFGR](AArch32-amcfgr.md), [AMCGCR](AArch32-amcgcr.md), [AMCNTENCLR0](AArch32-amcntenclr0.md), [AMCNTENCLR1](AArch32-amcntenclr1.md), [AMCNTENSET0](AArch32-amcntenset0.md), [AMCNTENSET1](AArch32-amcntenset1.md), [AMCR](AArch32-amcr.md), [AMEVTYPER0\<n\>](AArch32-amevtyper0n.md), and [AMEVTYPER1\<n\>](AArch32-amevtyper1n.md).
- In AArch32 state, MCRR or MRRC accesses to [AMEVCNTR0\<n\>](AArch32-amevcntr0n.md) and [AMEVCNTR1\<n\>](AArch32-amevcntr1n.md), are trapped to EL2, reported using EC syndrome value `0x04`.

| TAM | Meaning |
| --- | --- |
| 0b0 | Accesses from EL1 and EL0 to Activity Monitors System registers are not trapped. |
| 0b1 | Accesses from EL1 and EL0 to Activity Monitors System registers are trapped to EL2, when EL2 is enabled in the current Security state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [29:21]

Reserved, **RES0**.

#### TTA, bit [20] (E2H0 variant) when System register access to the trace unit registers is implemented

Traps System register accesses to all implemented trace System registers from both Execution states to EL2, when EL2 is enabled in the current Security state, as follows:

- In AArch64 state, accesses to trace System registers with op0=2, op1=1, and CRn<`0b1000` are trapped to EL2, reported using EC syndrome value `0x18`.
- In AArch32 state, MRC or MCR accesses to trace System registers with cpnum=14, opc1=1, and CRn<`0b1000` are trapped to EL2, reported using EC syndrome value `0x05`.

| TTA | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Any attempt at EL0, EL1, or EL2, to execute a System register access to an implemented trace System register is trapped to EL2, when EL2 is enabled in the current Security state, unless it is trapped by one of the following controls:<br>• [CPACR_EL1](AArch64-cpacr_el1.md).TTA.<br>• [CPACR](AArch32-cpacr.md).TRCDIS. |

> - FEAT_ETMv4 and FEAT_ETE do not permit EL0 to access the trace System registers. EL0 accesses to the trace System registers are **UNDEFINED**, and any resulting exception is higher priority than an exception that would be generated because the value of this field is 1.
> - EL2 does not provide traps on trace register accesses through the optional memory-mapped interface.

System register accesses to the trace System registers can have side-effects. When a System register access is trapped, any side-effects that are normally associated with the access do not occur before the exception is taken.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [19:14]

Reserved, **RES0**.

#### Bit [13]

Reserved, **RES1**.

#### TSM, bit [12] when FEAT_SME is implemented

Traps execution at EL2, EL1, and EL0 of SME instructions, SVE instructions when FEAT_SVE is not implemented or the PE is in Streaming SVE mode, and instructions that directly access the [SVCR](AArch64-svcr.md), [SMCR_EL1](AArch64-smcr_el1.md), or [SMCR_EL2](AArch64-smcr_el2.md) System registers to EL2, when EL2 is enabled in the current Security state.

When instructions that directly access the [SVCR](AArch64-svcr.md) System register are trapped with reference to this control, the `MSR SVCRSM`, `MSR SVCRZA`, and `MSR SVCRSMZA` instructions are also trapped.

The exception is reported using EC syndrome value `0x1D`, with an ISS code of `0x0000000`.

This field does not affect whether Streaming SVE or SME register values are valid.

A trap taken as a result of CPTR_EL2.TSM has precedence over a trap taken as a result of CPTR_EL2.TFP.

| TSM | Meaning |
| --- | --- |
| 0b0 | This control does not cause execution of any instructions to be trapped. |
| 0b1 | This control causes execution of these instructions at EL2, EL1, and EL0 to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES1**.

#### Bit [11]

Reserved, **RES0**.

#### TFP, bit [10]

Traps execution of instructions which access the Advanced SIMD and floating-point functionality, from both Execution states to EL2, when EL2 is enabled in the current Security state, as follows:

- In AArch64 state, accesses to the following registers are trapped to EL2, reported using EC syndrome value `0x07`:
  - [FPCR](AArch64-fpcr.md), [FPSR](AArch64-fpsr.md), [FPEXC32_EL2](AArch64-fpexc32_el2.md), and any of the SIMD and floating-point registers V0-V31, including their views as D0-D31 registers or S0-31 registers.
  - If FEAT_FPMR is implemented, [FPMR](AArch64-fpmr.md).
- In AArch32 state, accesses to the following registers are trapped to EL2, reported using EC syndrome value `0x07`:
  - [MVFR0](AArch32-mvfr0.md), [MVFR1](AArch32-mvfr1.md), [MVFR2](AArch32-mvfr2.md), [FPSCR](AArch32-fpscr.md), [FPEXC](AArch32-fpexc.md), and any of the SIMD and floating-point registers Q0-15, including their views as D0-D31 registers or S0-31 registers. For the purposes of this trap, the architecture defines a VMSR access to [FPSID](AArch32-fpsid.md) from EL1 or higher as an access to a SIMD and floating-point register. Otherwise, permitted VMSR accesses to [FPSID](AArch32-fpsid.md) are ignored.

Traps execution at the same Exception levels of SME and SVE instructions to EL2, when EL2 is enabled in the current Security state. The exception is reported using EC syndrome value `0x07`.

A trap taken as a result of CPTR_EL2.TSM has precedence over a trap taken as a result of CPTR_EL2.TFP.

A trap taken as a result of CPTR_EL2.TZ has precedence over a trap taken as a result of CPTR_EL2.TFP.

| TFP | Meaning |
| --- | --- |
| 0b0 | This control does not cause execution of any instructions to be trapped. |
| 0b1 | This control causes execution of these instructions at EL2, EL1, and EL0 to be trapped. |

> [FPEXC32_EL2](AArch64-fpexc32_el2.md) is not accessible from EL0 using AArch64.
>
> [FPSID](AArch32-fpsid.md), [MVFR0](AArch32-mvfr0.md), [MVFR1](AArch32-mvfr1.md), and [FPEXC](AArch32-fpexc.md) are not accessible from EL0 using AArch32.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [9]

Reserved, **RES1**.

#### TZ, bit [8] when FEAT_SVE is implemented

Traps execution at EL2, EL1, and EL0 of SVE instructions when the PE is not in Streaming SVE mode, and instructions that directly access the [ZCR_EL2](AArch64-zcr_el2.md) or [ZCR_EL1](AArch64-zcr_el1.md) System registers to EL2, when EL2 is enabled in the current Security state.

The exception is reported using EC syndrome value `0x19`.

A trap taken as a result of CPTR_EL2.TZ has precedence over a trap taken as a result of CPTR_EL2.TFP.

| TZ | Meaning |
| --- | --- |
| 0b0 | This control does not cause execution of any instructions to be trapped. |
| 0b1 | This control causes execution of these instructions at EL2, EL1, and EL0 to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES1**.

#### Bits [7:0]

Reserved, **RES1**.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name CPTR_EL2 or CPACR_EL1 are not guaranteed to be ordered with respect to accesses using the other accessor name.

If FEAT_SRMASK is implemented, accesses to CPTR_EL2 are masked by [CPTRMASK_EL2](AArch64-cptrmask_el2.md).

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CPTR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0001, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().TCPAC == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TCPAC == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = CPTR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = CPTR_EL2();
end;
```

```asm
MSR CPTR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0001, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().TCPAC == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TCPAC == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        CPTR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    CPTR_EL2() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, CPACR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0000, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TCPAC == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && CPTR_EL2().TCPAC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().CPACR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TCPAC == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x100);
    else
        X{64}(t) = CPACR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TCPAC == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = CPTR_EL2();
    else
        X{64}(t) = CPACR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = CPACR_EL1();
end;
```

#### When FEAT_VHE is implemented

```asm
MSR CPACR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0000, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TCPAC == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && CPTR_EL2().TCPAC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().CPACR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TCPAC == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x100) = X{64}(t);
    else
        CPACR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TCPAC == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        CPTR_EL2() = X{64}(t);
    else
        CPACR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    CPACR_EL1() = X{64}(t);
end;
```
