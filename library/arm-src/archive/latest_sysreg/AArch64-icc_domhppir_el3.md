# ICC_DOMHPPIR_EL3 — Interrupt Controller Domain Highest Priority Pending Interrupt Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_domhppir_el3.html)

Reports whether there are HPPIs for non-EL3 Interrupt Domains.

### Configuration

This register is present only when FEAT_GCIE is implemented, EL3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_DOMHPPIR_EL3 are **UNDEFINED**.

### Attributes

ICC_DOMHPPIR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:4]` | RES0 |
| `[3]` | P_HPPI |
| `[2]` | RL_HPPI |
| `[1]` | S_HPPI |
| `[0]` | NS_HPPI |

#### Bits [63:4]

Reserved, **RES0**.

#### P_HPPI, bit [3]

Preemptive HPPI for the Preemptive Interrupt Domain valid bit.

| P_HPPI | Meaning |
| --- | --- |
| 0b0 | There is no Preemptive HPPI of Sufficient priority for the Preemptive Interrupt Domain. |
| 0b1 | There is a Preemptive HPPI of Sufficient priority for the Preemptive Interrupt Domain. |

Accessing this field has the following behavior:

- When HavePreemptiveDomain(), access to this field is **RO**.
- Otherwise, access to this field is ****RES0****.

#### RL_HPPI, bit [2]

HPPI for Realm Interrupt Domain valid bit.

| RL_HPPI | Meaning |
| --- | --- |
| 0b0 | There is no HPPI of Sufficient priority for Realm Interrupt Domain. |
| 0b1 | There is an HPPI of Sufficient priority for Realm Interrupt Domain. |

Accessing this field has the following behavior:

- When IsGICDomainImplemented(GICDomain_RL), access to this field is **RO**.
- Otherwise, access to this field is ****RES0****.

#### S_HPPI, bit [1]

HPPI for Secure Interrupt Domain valid bit.

| S_HPPI | Meaning |
| --- | --- |
| 0b0 | There is no HPPI of Sufficient priority for Secure Interrupt Domain. |
| 0b1 | There is an HPPI of Sufficient priority for Secure Interrupt Domain. |

Accessing this field has the following behavior:

- When IsGICDomainImplemented(GICDomain_S), access to this field is **RO**.
- Otherwise, access to this field is ****RES0****.

#### NS_HPPI, bit [0]

HPPI for Non-secure Interrupt Domain valid bit.

| NS_HPPI | Meaning |
| --- | --- |
| 0b0 | There is no HPPI of Sufficient priority for Non-secure Interrupt Domain. |
| 0b1 | There is an HPPI of Sufficient priority for Non-secure Interrupt Domain. |

Accessing this field has the following behavior:

- When IsGICDomainImplemented(GICDomain_NS), access to this field is **RO**.
- Otherwise, access to this field is ****RES0****.

## Access Instructions

This register is Read-only.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_DOMHPPIR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1000, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = Read_ICC_DOMHPPIR_EL3();
end;
```
