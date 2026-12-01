# SPMROOTCR_EL3 — System Performance Monitors Root and Realm Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-spmrootcr_el3.html)

Controls observability of Root and Realm events by System PMU \<s\>.

### Configuration

This register is present only when FEAT_RME is implemented, FEAT_SPMU is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to SPMROOTCR_EL3 are **UNDEFINED**.

### Attributes

SPMROOTCR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | IMPLEMENTATION DEFINED |
| `[31]` | RAO |
| `[30:4]` | RES0 |
| `[3]` | NAO |
| `[2]` | RES0 |
| `[1]` | RLO |
| `[0]` | RTO |

#### IMPLEMENTATION DEFINED, bits [63:32]

**IMPLEMENTATION DEFINED** observation controls. Additional **IMPLEMENTATION DEFINED** bits to control certain types of filter or events by System PMU \<s\>.

The reset behavior of this field is:

- On a System PMU reset, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Bit [31]

Reserved, RAO.

Indicates SPMROOTCR_EL3 is implemented by System PMU \<s\>.

#### Bits [30:4]

Reserved, **RES0**.

#### NAO, bit [3] when System PMU <s> can count or monitor non-attributable events

Non-attributable Observation. Controls whether events or monitorable characteristics not attributable with any source can be monitored by System PMU \<s\>.

| NAO | Meaning |
| --- | --- |
| 0b0 | Events not attributable with any event source are not counted by System PMU \<s\>. |
| 0b1 | Counting non-attributable events by System PMU \<s\> is not prevented by this mechanism. |

When both SPMROOTCR_EL3 and [SPMSCR_EL1](AArch64-spmscr_el1.md) are implemented, non-attributable events are counted only if both SPMROOTCR_EL3.NAO is 1 and [SPMSCR_EL1](AArch64-spmscr_el1.md).{NAO, SO} is nonzero.

SPMROOTCR_EL3.NAO has the opposite reset polarity to [SPMSCR_EL1](AArch64-spmscr_el1.md).NAO.

The reset behavior of this field is:

- On a System PMU reset, this field resets to `'1'`.

#### Otherwise

Reserved, **RES0**.

#### Bit [2]

Reserved, **RES0**.

#### RLO, bit [1]

Realm Observation. Controls whether events or monitorable characteristics attributable to a Realm event source can be monitored by System PMU \<s\>.

| RLO | Meaning |
| --- | --- |
| 0b0 | Events attributable to a Realm event source are not counted by System PMU \<s\>. |
| 0b1 | Counting events by System PMU \<s\> that are attributable to a Realm event source is not prevented by this mechanism. |

The reset behavior of this field is:

- On a System PMU reset, this field resets to `'0'`.

#### RTO, bit [0]

Root Observation. Controls whether events or monitorable characteristics attributable to a Root event source can be monitored by System PMU \<s\>.

| RTO | Meaning |
| --- | --- |
| 0b0 | Events attributable to a Root event source are not counted by System PMU \<s\>. |
| 0b1 | Counting events by System PMU \<s\> that are attributable to a Root event source is not prevented by this mechanism. |

The reset behavior of this field is:

- On a System PMU reset, this field resets to `'0'`.

## Access Instructions

To access SPMROOTCR_EL3 for System PMU \<s\>, set [SPMSELR_EL0](AArch64-spmselr_el0.md).SYSPMUSEL to s.

SPMROOTCR_EL3 reads-as-zero and ignores writes if any of the following are true:

- System PMU \<s\> is not implemented.
- System PMU \<s\> does not implement SPMROOTCR_EL3.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SPMROOTCR_EL3
```

Encoding: `(op0 = 0b10, op1 = 0b110, CRn = 0b1001, CRm = 0b1110, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = SPMROOTCR_EL3(UInt(SPMSELR_EL0().SYSPMUSEL));
end;
```

```asm
MSR SPMROOTCR_EL3, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b110, CRn = 0b1001, CRm = 0b1110, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().SPMROOTCR_EL3 == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        SPMROOTCR_EL3(UInt(SPMSELR_EL0().SYSPMUSEL)) = X{64}(t);
    end;
end;
```
