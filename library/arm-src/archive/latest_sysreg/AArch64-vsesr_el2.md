# VSESR_EL2 — Virtual SError Exception Syndrome Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-vsesr_el2.html)

Provides the syndrome value reported to software on taking a virtual SError exception to EL1, or on executing an `ESB` instruction at EL1.

When the virtual SError exception injected using [HCR_EL2](AArch64-hcr_el2.md).VSE is taken to EL1 using AArch64, then the syndrome value is reported in [ESR_EL1](AArch64-esr_el1.md).

When the virtual SError exception injected using [HCR_EL2](AArch64-hcr_el2.md).VSE is taken to EL1 using AArch32, then the syndrome value is reported in [DFSR](AArch32-dfsr.md).{AET, ExT} and the remainder of [DFSR](AArch32-dfsr.md) is set as defined by VMSAv8-32. For more information, see The AArch32 Virtual Memory System Architecture.

When the virtual SError exception injected using [HCR_EL2](AArch64-hcr_el2.md).VSE is deferred by an `ESB` instruction, then the syndrome value is written to [VDISR_EL2](AArch64-vdisr_el2.md).

### Configuration

AArch64 System register VSESR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [VDFSR[31:0]](AArch32-vdfsr.md).

This register is present only when FEAT_RAS is implemented. Otherwise, direct accesses to VSESR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

VSESR_EL2 is a 64-bit register.

## Field descriptions

### When EL1 is using AArch32:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:14]` | AET |
| `[13]` | RES0 |
| `[12]` | ExT |
| `[11:0]` | RES0 |

#### Bits [63:16]

Reserved, **RES0**.

#### AET, bits [15:14]

When a virtual SError exception is taken to EL1 using AArch32, [DFSR](AArch32-dfsr.md)[15:14] is set to VSESR_EL2.AET.

When a virtual SError exception is deferred by an `ESB` instruction, [VDISR_EL2](AArch64-vdisr_el2.md)[15:14] is set to VSESR_EL2.AET.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [13]

Reserved, **RES0**.

#### ExT, bit [12]

When a virtual SError exception is taken to EL1 using AArch32, [DFSR](AArch32-dfsr.md)[12] is set to VSESR_EL2.ExT.

When a virtual SError exception is deferred by an `ESB` instruction, [VDISR_EL2](AArch64-vdisr_el2.md)[12] is set to VSESR_EL2.ExT.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [11:0]

Reserved, **RES0**.

### When EL1 is using AArch64:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:25]` | RES0 |
| `[24]` | IDS |
| `[23:0]` | ISS |

#### Bits [63:25]

Reserved, **RES0**.

#### IDS, bit [24]

When a virtual SError exception is taken to EL1 using AArch64, [ESR_EL1](AArch64-esr_el1.md)[24] is set to VSESR_EL2.IDS.

When a virtual SError exception is deferred by an `ESB` instruction, [VDISR_EL2](AArch64-vdisr_el2.md)[24] is set to VSESR_EL2.IDS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ISS, bits [23:0]

When a virtual SError exception is taken to EL1 using AArch64, [ESR_EL1](AArch64-esr_el1.md)[23:0] is set to VSESR_EL2.ISS.

When a virtual SError exception is deferred by an `ESB` instruction, [VDISR_EL2](AArch64-vdisr_el2.md)[23:0] is set to VSESR_EL2.ISS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, VSESR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0101, CRm = 0b0010, op2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_RAS) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x508);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = VSESR_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = VSESR_EL2();
end;
```

```asm
MSR VSESR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0101, CRm = 0b0010, op2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_RAS) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x508) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    VSESR_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    VSESR_EL2() = X{64}(t);
end;
```
