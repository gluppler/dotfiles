# AMCG1IDR_EL0 — Activity Monitors Counter Group 1 Identification Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-amcg1idr_el0.html)

Defines which auxiliary counters are implemented, and which of them have a corresponding virtual offset register, [AMEVCNTVOFF1\<n\>_EL2](AArch64-amevcntvoff1n_el2.md) implemented.

### Configuration

This register is present only when FEAT_AMUv1p1 is implemented. Otherwise, direct accesses to AMCG1IDR_EL0 are **UNDEFINED**.

### Attributes

AMCG1IDR_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | AMEVCNTOFF115_EL2 |
| `[30]` | AMEVCNTOFF114_EL2 |
| `[29]` | AMEVCNTOFF113_EL2 |
| `[28]` | AMEVCNTOFF112_EL2 |
| `[27]` | AMEVCNTOFF111_EL2 |
| `[26]` | AMEVCNTOFF110_EL2 |
| `[25]` | AMEVCNTOFF19_EL2 |
| `[24]` | AMEVCNTOFF18_EL2 |
| `[23]` | AMEVCNTOFF17_EL2 |
| `[22]` | AMEVCNTOFF16_EL2 |
| `[21]` | AMEVCNTOFF15_EL2 |
| `[20]` | AMEVCNTOFF14_EL2 |
| `[19]` | AMEVCNTOFF13_EL2 |
| `[18]` | AMEVCNTOFF12_EL2 |
| `[17]` | AMEVCNTOFF11_EL2 |
| `[16]` | AMEVCNTOFF10_EL2 |
| `[15]` | AMEVCNTR115_EL0 |
| `[14]` | AMEVCNTR114_EL0 |
| `[13]` | AMEVCNTR113_EL0 |
| `[12]` | AMEVCNTR112_EL0 |
| `[11]` | AMEVCNTR111_EL0 |
| `[10]` | AMEVCNTR110_EL0 |
| `[9]` | AMEVCNTR19_EL0 |
| `[8]` | AMEVCNTR18_EL0 |
| `[7]` | AMEVCNTR17_EL0 |
| `[6]` | AMEVCNTR16_EL0 |
| `[5]` | AMEVCNTR15_EL0 |
| `[4]` | AMEVCNTR14_EL0 |
| `[3]` | AMEVCNTR13_EL0 |
| `[2]` | AMEVCNTR12_EL0 |
| `[1]` | AMEVCNTR11_EL0 |
| `[0]` | AMEVCNTR10_EL0 |

#### Bits [63:32]

Reserved, **RES0**.

#### AMEVCNTOFF1<n>_EL2, bit [n+16], for n = 15 to 0

Indicates which implemented auxiliary counters have a corresponding virtual offset register, [AMEVCNTVOFF1\<n\>_EL2](AArch64-amevcntvoff1n_el2.md) implemented.

| AMEVCNTOFF1\<n\>_EL2 | Meaning |
| --- | --- |
| 0b0 | [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) does not have an offset, or is not implemented. |
| 0b1 | The offset [AMEVCNTVOFF1\<n\>_EL2](AArch64-amevcntvoff1n_el2.md) is implemented for [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md). |

#### AMEVCNTR1<n>_EL0, bit [n], for n = 15 to 0

Indicates which auxiliary counters [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) are implemented.

| AMEVCNTR1\<n\>_EL0 | Meaning |
| --- | --- |
| 0b0 | [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) is not implemented. |
| 0b1 | [AMEVCNTR1\<n\>_EL0](AArch64-amevcntr1n_el0.md) is implemented. |

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AMCG1IDR_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b0010, op2 = 0b110)`

```asl
if !IsFeatureImplemented(FEAT_AMUv1p1) then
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
        X{64}(t) = AMCG1IDR_EL0();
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
        X{64}(t) = AMCG1IDR_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CPTR_EL3().TAM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = AMCG1IDR_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = AMCG1IDR_EL0();
end;
```
