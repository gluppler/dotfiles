# ICC_CR0_EL3 — Interrupt Controller Physical Control Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_cr0_el3.html)

Controls behavior of the CPU interface in the EL3 Interrupt Domain.

### Configuration

AArch64 System register ICC_CR0_EL3 bits [2:1] are architecturally mapped to AArch64 System register [ICC_CR0_EL1[2:1]](AArch64-icc_cr0_el1.md) when FEAT_EL3 is implemented.

This register is present only when FEAT_GCIE is implemented, FEAT_EL3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_CR0_EL3 are **UNDEFINED**.

### Attributes

ICC_CR0_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:34]` | RES0 |
| `[33:32]` | PID |
| `[31:3]` | RES0 |
| `[2]` | LINK_IDLE |
| `[1]` | LINK |
| `[0]` | EN |

#### Bits [63:34]

Reserved, **RES0**.

#### PID, bits [33:32]

Preemptive Interrupt Domain.

The PE behaves as if there is no Preemptive Interrupt Domain when any of the following are true:

- This field is set to `0b10`.
- This field is set to an Interrupt Domain that is not implemented.

| PID | Meaning |
| --- | --- |
| 0b00 | Secure Interrupt Domain |
| 0b01 | Non-secure Interrupt Domain |
| 0b10 | None |
| 0b11 | Realm Interrupt Domain |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### Bits [31:3]

Reserved, **RES0**.

#### LINK_IDLE, bit [2]

Whether the link between the CPU interface and the IRI is in the process of connecting or disconnecting.

| LINK_IDLE | Meaning |
| --- | --- |
| 0b0 | The link between the CPU interface and the IRI is in the process of connecting or disconnecting. |
| 0b1 | The link between the CPU interface and the IRI is not in the process of connecting or disconnecting. |

When this field is 0, if the system has been properly configured and a connection can be made between the CPU interface and the IRI, the field will become 1 in finite time. If the system has not been properly configured and an attempt to connect the CPU interface to the IRI is made, this field may remain 0 indefinitely.

In an implementation where the CPU interface is always connected to the IRI, this field is permitted to be implemented as RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### LINK, bit [1]

Whether the link between the CPU interface and the IRI is connected.

| LINK | Meaning |
| --- | --- |
| 0b0 | The link between the CPU interface and the IRI is disconnected. |
| 0b1 | The link between the CPU interface and the IRI is connected. |

On a read, all of the following are true:

- If LINK_IDLE is 1, LINK indicates whether the link is connected.
- If LINK_IDLE is 0 and LINK is 0, the link is in the process of disconnecting.
- If LINK_IDLE is 0 and LINK is 1, the link is in the process of connecting.

On a write, all of the following are true:

- Writing 1 connects the link.
- Writing 0 disconnects the link.
- The process of connecting or disconnecting the link is complete when LINK_IDLE is 1.
- A write that does not change the value of this field has no effect.

In an implementation where the CPU interface is always connected to the IRI, this field is permitted to be implemented as RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **IMPLEMENTATION DEFINED** value.

Accessing this field has the following behavior:

- When ICC_CR0_EL3.LINK_IDLE == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### EN, bit [0]

Enable interrupts for the EL3 Interrupt Domain.

When this field is set to 0, the PE behaves as if there is no HPPI of Sufficient priority in the EL3 Interrupt Domain.

| EN | Meaning |
| --- | --- |
| 0b0 | Disabled. |
| 0b1 | Enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_CR0_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1001, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICC_CR0_EL3();
end;
```

```asm
MSR ICC_CR0_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1001, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    ICC_CR0_EL3() = X{64}(t);
end;
```
