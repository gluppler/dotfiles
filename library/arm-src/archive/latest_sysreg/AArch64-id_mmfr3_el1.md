# ID_MMFR3_EL1 — AArch32 Memory Model Feature Register 3

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_mmfr3_el1.html)

Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register ID_MMFR3_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ID_MMFR3[31:0]](AArch32-id_mmfr3.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_MMFR3_EL1 are **UNDEFINED**.

### Attributes

ID_MMFR3_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | Supersec |
| `[27:24]` | CMemSz |
| `[23:20]` | CohWalk |
| `[19:16]` | PAN |
| `[15:12]` | MaintBcst |
| `[11:8]` | BPMaint |
| `[7:4]` | CMaintSW |
| `[3:0]` | CMaintVA |

#### Bits [63:32]

Reserved, **RES0**.

#### Supersec, bits [31:28]

Supersections. On a VMSA implementation, indicates whether Supersections are supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Supersec | Meaning |
| --- | --- |
| 0b0000 | Supersections supported. |
| 0b1111 | Supersections not supported. |

All other values are reserved.

In Armv8-A, the permitted values are `0b0000` and `0b1111`.

Access to this field is **RO**.

#### CMemSz, bits [27:24]

Cached Memory Size. Indicates the physical memory size supported by the caches.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CMemSz | Meaning |
| --- | --- |
| 0b0000 | 4GB, corresponding to a 32-bit physical address range. |
| 0b0001 | 64GB, corresponding to a 36-bit physical address range. |
| 0b0010 | 1TB or more, corresponding to a 40-bit or larger physical address range. |

All other values are reserved.

In Armv8-A, the permitted values are `0b0000`, `0b0001`, and `0b0010`.

Access to this field is **RO**.

#### CohWalk, bits [23:20]

Coherent Walk. Indicates whether Translation table updates require a clean to the Point of Unification.:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CohWalk | Meaning |
| --- | --- |
| 0b0000 | Updates to the translation tables require a clean to the Point of Unification to ensure visibility by subsequent translation table walks. |
| 0b0001 | Updates to the translation tables do not require a clean to the Point of Unification to ensure visibility by subsequent translation table walks. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### PAN, bits [19:16]

Privileged Access Never. Indicates support for the PAN bit in [CPSR](AArch32-cpsr.md), [SPSR](AArch32-spsr.md), and [DSPSR](AArch32-dspsr.md) in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PAN | Meaning |
| --- | --- |
| 0b0000 | PAN not supported. |
| 0b0001 | PAN supported. |
| 0b0010 | PAN supported and [ATS1CPRP](AArch32-ats1cprp.md) and [ATS1CPWP](AArch32-ats1cpwp.md) instructions supported. |

All other values are reserved.

FEAT_PAN implements the functionality identified by the value `0b0001`.

FEAT_PAN2 implements the functionality added by the value `0b0010`.

From Armv8.1, the value `0b0000` is not permitted.

From Armv8.2, the value `0b0001` is not permitted.

Access to this field is **RO**.

#### MaintBcst, bits [15:12]

Maintenance Broadcast. Indicates whether Cache, TLB, and branch predictor operations are broadcast.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MaintBcst | Meaning |
| --- | --- |
| 0b0000 | Cache, TLB, and branch predictor operations only affect local structures. |
| 0b0001 | Cache and branch predictor operations affect structures according to shareability and defined behavior of instructions. TLB operations only affect local structures. |
| 0b0010 | Cache, TLB, and branch predictor operations affect structures according to shareability and defined behavior of instructions. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### BPMaint, bits [11:8]

Branch Predictor Maintenance. Indicates the supported branch predictor maintenance operations in an implementation with hierarchical cache maintenance operations.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BPMaint | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Supported branch predictor maintenance operations are:<br>• Invalidate all branch predictors. |
| 0b0010 | As for `0b0001`, and adds:<br>• Invalidate branch predictors by VA. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### CMaintSW, bits [7:4]

Cache Maintenance by Set/Way. Indicates the supported cache maintenance operations by set/way, in an implementation with hierarchical caches.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CMaintSW | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Supported hierarchical cache maintenance instructions by set/way are:<br>• Invalidate data cache by set/way.<br>• Clean data cache by set/way.<br>• Clean and invalidate data cache by set/way. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

In a unified cache implementation, the data cache maintenance operations apply to the unified caches.

Access to this field is **RO**.

#### CMaintVA, bits [3:0]

Cache Maintenance by Virtual Address. Indicates the supported cache maintenance operations by VA, in an implementation with hierarchical caches.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CMaintVA | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Supported hierarchical cache maintenance operations by VA are:<br>• Invalidate data cache by VA.<br>• Clean data cache by VA.<br>• Clean and invalidate data cache by VA.<br>• Invalidate instruction cache by VA.<br>• Invalidate all instruction cache entries. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

In a unified cache implementation, data cache maintenance operations apply to the unified caches, and the instruction cache maintenance instructions are not implemented.

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63:0]` | UNKNOWN |

#### Bits [63:0]

Reserved, **UNKNOWN**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_MMFR3_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0001, op2 = 0b111)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    UnimplementedIDRegister();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_IDST) then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_MMFR3_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_MMFR3_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_MMFR3_EL1();
end;
```
