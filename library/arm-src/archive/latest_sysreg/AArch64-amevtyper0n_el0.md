# AMEVTYPER0<n>_EL0, n = 0 - 3 — Activity Monitors Event Type Registers 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-amevtyper0n_el0.html)

Provides information on the events that an architected activity monitor event counter [AMEVCNTR0\<n\>_EL0](AArch64-amevcntr0n_el0.md) counts.

### Configuration

AArch64 System register AMEVTYPER0\<n\>_EL0 bits [31:0] are architecturally mapped to AArch32 System register [AMEVTYPER0\<n\>[31:0]](AArch32-amevtyper0n.md).

AArch64 System register AMEVTYPER0\<n\>_EL0 bits [31:0] are architecturally mapped to External register [AMEVTYPER0\<n\>[31:0]](amu.amevtyper0n.md).

This register is present only when FEAT_AMUv1 is implemented. Otherwise, direct accesses to AMEVTYPER0\<n\>_EL0 are **UNDEFINED**.

### Attributes

AMEVTYPER0\<n\>_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | evtCount |

#### Bits [63:16]

Reserved, **RES0**.

#### evtCount, bits [15:0]

Event to count. The event number of the event that is counted by the architected activity monitor event counter [AMEVCNTR0\<n\>_EL0](AArch64-amevcntr0n_el0.md). The value of this field is architecturally mandated for each architected counter.

The following table shows the mapping between required event numbers and the corresponding counters:

| evtCount | Meaning | Applies when |
| --- | --- | --- |
| 0x0011 | Processor frequency cycles. | When n == 0 |
| 0x4004 | Constant frequency cycles. | When n == 1 |
| 0x0008 | Instructions retired. | When n == 2 |
| 0x4005 | Memory stall cycles. | When n == 3 |

Access to this field is **RO**.

## Access Instructions

If \<n\> is greater than or equal to the number of architected activity monitor event counters, reads and writes of AMEVTYPER0\<n\>_EL0 are **UNDEFINED**.

> [AMCGCR_EL0](AArch64-amcgcr_el0.md).CG0NC identifies the number of architected activity monitor event counters.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AMEVTYPER0<m>_EL0 ; Where m = 0-3
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b011:m[3], op2 = m[2:0])`

```asl
let m:integer = UInt(CRm[0] :: op2[2:0]);

if !IsFeatureImplemented(FEAT_AMUv1) then
    Undefined();
elsif m >= 4 then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if AMUSERENR_EL0().EN == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMEVTYPER0_EL0(m);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && CPTR_EL2().TAM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMEVTYPER0_EL0(m);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMEVTYPER0_EL0(m);
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = AMEVTYPER0_EL0(m);
end;
```
