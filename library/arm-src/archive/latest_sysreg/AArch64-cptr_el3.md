# CPTR_EL3 — Architectural Feature Trap Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-cptr_el3.html)

Controls trapping to EL3 of accesses to [CPACR](AArch32-cpacr.md), [CPACR_EL1](AArch64-cpacr_el1.md), [HCPTR](AArch32-hcptr.md), [CPTR_EL2](AArch64-cptr_el2.md), trace, Activity Monitor, SME, Streaming SVE, SVE, and Advanced SIMD and floating-point functionality.

### Configuration

This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to CPTR_EL3 are **UNDEFINED**.

### Attributes

CPTR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | TCPAC |
| `[30]` | TAM |
| `[29:21]` | RES0 |
| `[20]` | TTA |
| `[19:13]` | RES0 |
| `[12]` | ESM |
| `[11]` | RES0 |
| `[10]` | TFP |
| `[9]` | RES0 |
| `[8]` | EZ |
| `[7:0]` | RES0 |

#### Bits [63:32]

Reserved, **RES0**.

#### TCPAC, bit [31]

Traps all of the following to EL3, from both Execution states and any Security state.

- EL2 accesses to [CPTR_EL2](AArch64-cptr_el2.md), reported using EC syndrome value `0x18`, or [HCPTR](AArch32-hcptr.md), reported using EC syndrome value `0x03`.
- EL2 and EL1 accesses to [CPACR_EL1](AArch64-cpacr_el1.md) reported using EC syndrome value `0x18`, or [CPACR](AArch32-cpacr.md) reported using EC syndrome value `0x03`.

When CPTR_EL3.TCPAC is:

| TCPAC | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL2 accesses to the [CPTR_EL2](AArch64-cptr_el2.md) or [HCPTR](AArch32-hcptr.md), and EL2 and EL1 accesses to the [CPACR_EL1](AArch64-cpacr_el1.md) or [CPACR](AArch32-cpacr.md), are trapped to EL3, unless they are trapped by [CPTR_EL2](AArch64-cptr_el2.md).TCPAC. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### TAM, bit [30] when FEAT_AMUv1 is implemented

Trap Activity Monitor access. Traps EL2, EL1, and EL0 accesses to all Activity Monitors System registers to EL3.

Accesses to the Activity Monitors System registers are trapped as follows:

- In AArch64 state, the following registers are trapped to EL3 and reported using EC syndrome value `0x18`:
  - [AMUSERENR_EL0](AArch64-amuserenr_el0.md), [AMCFGR_EL0](AArch64-amcfgr_el0.md), [AMCGCR_EL0](AArch64-amcgcr_el0.md), [AMCNTENCLR0_EL0](AArch64-amcntenclr0_el0.md), [AMCNTENCLR1_EL0](AArch64-amcntenclr1_el0.md), [AMCNTENSET0_EL0](AArch64-amcntenset0_el0.md), [AMCNTENSET1_EL0](AArch64-amcntenset1_el0.md), [AMCR_EL0](AArch64-amcr_el0.md), [AMEVCNTR0\<n\>_EL0](AArch64-amevcntr0n_el0.md), [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md), [AMEVTYPER0\<n\>_EL0](AArch64-amevtyper0n_el0.md), and [AMEVTYPER1\<n\>_EL0](AArch64-amevtyper1n_el0.md).
- In AArch32 state, accesses with MRC or MCR to the following registers reported using EC syndrome value `0x03`:
  - [AMUSERENR](AArch32-amuserenr.md), [AMCFGR](AArch32-amcfgr.md), [AMCGCR](AArch32-amcgcr.md), [AMCNTENCLR0](AArch32-amcntenclr0.md), [AMCNTENCLR1](AArch32-amcntenclr1.md), [AMCNTENSET0](AArch32-amcntenset0.md), [AMCNTENSET1](AArch32-amcntenset1.md), [AMCR](AArch32-amcr.md), [AMEVTYPER0\<n\>](AArch32-amevtyper0n.md), and [AMEVTYPER1\<n\>](AArch32-amevtyper1n.md).
- In AArch32 state, accesses with MRRC or MCRR to the following registers, reported using EC syndrome value `0x04`:
  - [AMEVCNTR0\<n\>](AArch32-amevcntr0n.md), [AMEVCNTR1\<n\>](AArch32-amevcntr1n.md).

| TAM | Meaning |
| --- | --- |
| 0b0 | Accesses from EL2, EL1, and EL0 to Activity Monitors System registers are not trapped. |
| 0b1 | Accesses from EL2, EL1, and EL0 to Activity Monitors System registers are trapped to EL3. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [29:21]

Reserved, **RES0**.

#### TTA, bit [20] when System register access to the trace unit registers is implemented

Traps System register accesses. Accesses to the trace System registers, from all Exception levels, any Security state, and both Execution states are trapped to EL3 as follows:

- In AArch64 state, trace System registers with op0=2, op1=1, and CRn<`0b1000` are trapped to EL3 and reported using EC syndrome value `0x18`.
- In AArch32 state, accesses using MCR or MRC to the trace System registers with cpnum=14, opc1=1, and CRn<`0b1000` are reported using EC syndrome value `0x05`.

| TTA | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Any System register access to the trace System registers is trapped to EL3, unless it is trapped by [CPACR](AArch32-cpacr.md).TRCDIS, [CPACR_EL1](AArch64-cpacr_el1.md).TTA, or [CPTR_EL2](AArch64-cptr_el2.md).TTA. |

> The ETMv4 architecture and ETE do not permit EL0 to access the trace System registers. If the trace unit implements FEAT_ETMv4 or FEAT_ETE, EL0 accesses to the trace System registers are **UNDEFINED**, and any resulting exception is higher priority than this trap exception.
>
> EL3 does not provide traps on trace System register accesses through the Memory-mapped interface.

System register accesses to the trace System registers can have side-effects. When a System register access is trapped, no side-effects occur before the exception is taken, see 'Configurable instruction controls'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [19:13]

Reserved, **RES0**.

#### ESM, bit [12] when FEAT_SME is implemented

Traps execution of SME instructions, SVE instructions when FEAT_SVE is not implemented or the PE is in Streaming SVE mode, and instructions that directly access the [SMCR_EL1](AArch64-smcr_el1.md), [SMCR_EL2](AArch64-smcr_el2.md), [SMCR_EL3](AArch64-smcr_el3.md), [SMPRI_EL1](AArch64-smpri_el1.md), [SMPRIMAP_EL2](AArch64-smprimap_el2.md), or [SVCR](AArch64-svcr.md) System registers, from all Exception levels and any Security state, to EL3.

When instructions that directly access the [SVCR](AArch64-svcr.md) System register are trapped with reference to this control, the `MSR SVCRSM`, `MSR SVCRZA`, and `MSR SVCRSMZA` instructions are also trapped.

When direct accesses to [SMPRI_EL1](AArch64-smpri_el1.md) and [SMPRIMAP_EL2](AArch64-smprimap_el2.md) are trapped, the exception is reported using EC syndrome value `0x18`. Otherwise, the exception is reported using EC syndrome value `0x1D`, with an ISS code of `0x0000000`.

This field does not affect whether Streaming SVE or SME register values are valid.

A trap taken as a result of CPTR_EL3.ESM has precedence over a trap taken as a result of CPTR_EL3.TFP.

| ESM | Meaning |
| --- | --- |
| 0b0 | This control causes execution of these instructions at all Exception levels to be trapped. |
| 0b1 | This control does not cause execution of any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [11]

Reserved, **RES0**.

#### TFP, bit [10]

Traps execution of instructions which access the Advanced SIMD and floating-point functionality, from all Exception levels, any Security state, and both Execution states, to EL3.

This includes the following registers, all reported using EC syndrome value `0x07`:

- [FPCR](AArch64-fpcr.md), [FPSR](AArch64-fpsr.md), [FPEXC32_EL2](AArch64-fpexc32_el2.md), and any of the SIMD and floating-point registers V0-V31, including their views as D0-D31 registers or S0-S31 registers.
- If FEAT_FPMR is implemented, [FPMR](AArch64-fpmr.md).
- [MVFR0](AArch32-mvfr0.md), [MVFR1](AArch32-mvfr1.md), [MVFR2](AArch32-mvfr2.md), [FPSCR](AArch32-fpscr.md), [FPEXC](AArch32-fpexc.md), and any of the SIMD and floating-point registers Q0-Q15, including their views as D0-D31 registers or S0-S31 registers.
- VMSR accesses to [FPSID](AArch32-fpsid.md).

Permitted VMSR accesses to [FPSID](AArch32-fpsid.md) are ignored, but for the purposes of this trap the architecture defines a VMSR access to the [FPSID](AArch32-fpsid.md) from EL1 or higher as an access to a SIMD and floating-point register.

Traps execution at all Exception levels of SME and SVE instructions to EL3 from any Security state. The exception is reported using EC syndrome value `0x07`.

A trap taken as a result of CPTR_EL3.ESM has precedence over a trap taken as a result of CPTR_EL3.TFP.

A trap taken as a result of CPTR_EL3.EZ has precedence over a trap taken as a result of CPTR_EL3.TFP.

| TFP | Meaning |
| --- | --- |
| 0b0 | This control does not cause execution of any instructions to be trapped. |
| 0b1 | This control causes execution of these instructions at all Exception levels to be trapped. |

> [FPEXC32_EL2](AArch64-fpexc32_el2.md) is not accessible from EL0 using AArch64.
>
> [FPSID](AArch32-fpsid.md), [MVFR0](AArch32-mvfr0.md), [MVFR1](AArch32-mvfr1.md), and [FPEXC](AArch32-fpexc.md) are not accessible from EL0 using AArch32.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [9]

Reserved, **RES0**.

#### EZ, bit [8] when FEAT_SVE is implemented

Traps execution of SVE instructions when the PE is not in Streaming SVE mode, and instructions that directly access the [ZCR_EL3](AArch64-zcr_el3.md), [ZCR_EL2](AArch64-zcr_el2.md), or [ZCR_EL1](AArch64-zcr_el1.md) System registers, from all Exception levels and any Security state, to EL3.

The exception is reported using EC syndrome value `0x19`.

A trap taken as a result of CPTR_EL3.EZ has precedence over a trap taken as a result of CPTR_EL3.TFP.

| EZ | Meaning |
| --- | --- |
| 0b0 | This control causes execution of these instructions at all Exception levels to be trapped. |
| 0b1 | This control does not cause execution of any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [7:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CPTR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0001, op2 = 0b010)`

```asl
if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = CPTR_EL3();
end;
```

```asm
MSR CPTR_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0001, op2 = 0b010)`

```asl
if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    CPTR_EL3() = X{64}(t);
end;
```
