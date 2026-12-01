# SCR2_EL3 — Secure Configuration Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-scr2_el3.html)

Defines the configuration of the current Security state.

### Configuration

This register is present only when FEAT_SCR2 is implemented, EL3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to SCR2_EL3 are **UNDEFINED**.

### Attributes

SCR2_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:3]` | RES0 |
| `[2]` | SRMASK2En |
| `[1]` | NV3En |
| `[0]` | FDIT |

#### Bits [63:3]

Reserved, **RES0**.

#### SRMASK2En, bit [2] when FEAT_SRMASK2 is implemented

Enables access to the following registers:

- [HCRMASK_EL2](AArch64-hcrmask_el2.md).
- [HCRXMASK_EL2](AArch64-hcrxmask_el2.md).
- If FEAT_NV3 is implemented, [NVHCRX_EL2](AArch64-nvhcrx_el2.md), [NVHCRMASK_EL2](AArch64-nvhcrmask_el2.md), and [NVHCRXMASK_EL2](AArch64-nvhcrxmask_el2.md).

| SRMASK2En | Meaning |
| --- | --- |
| 0b0 | EL2 accesses to the specified registers are trapped to EL3. |
| 0b1 | No accesses are trapped by this mechanism. |

Traps are reported using EC syndrome value `0x18`.

When EL3 is not implemented, the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### NV3En, bit [1] when FEAT_NV3 is implemented

Enables access to the [NVHCR_EL2](AArch64-nvhcr_el2.md) register at EL2.

| NV3En | Meaning |
| --- | --- |
| 0b0 | EL2 accesses to the specified register is trapped to EL3. The Effective value of [HCRX_EL2](AArch64-hcrx_el2.md).NVTGE is 0. |
| 0b1 | No accesses are trapped by this mechanism. |

Access to [NVHCR_EL2](AArch64-nvhcr_el2.md) is trapped to EL3 and reported using EC syndrome value `0x18`.

When EL3 is not implemented, the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### FDIT, bit [0] when FEAT_FDIT is implemented

Enforce data-independent timing for execution at EL2, EL1 and EL0.

| FDIT | Meaning |
| --- | --- |
| 0b0 | This control does not affect data-independent timing of execution. |
| 0b1 | Data-independent timing of execution is enforced. |

When EL3 is not implemented, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SCR2_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_SCR2) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = SCR2_EL3();
end;
```

```asm
MSR SCR2_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_SCR2) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    SCR2_EL3() = X{64}(t);
end;
```
