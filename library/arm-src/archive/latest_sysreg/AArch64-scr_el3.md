# SCR_EL3 — Secure Configuration Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-scr_el3.html)

Defines the configuration of the current Security state. It specifies:

- The Security state of EL0, EL1, and EL2. The Security state is Secure, Non-secure, or Realm.
- The Execution state at lower Exception levels.
- Whether IRQ, FIQ, SError exceptions, and External abort exceptions are taken to EL3.
- Whether various operations are trapped to EL3.

### Configuration

This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SCR_EL3 are **UNDEFINED**.

### Attributes

SCR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | RES0 |
| `[62]` | NSE |
| `[61]` | HACDBSEn |
| `[60]` | HDBSSEn |
| `[59]` | FGTEn2 |
| `[58]` | EnDSE |
| `[57]` | DSE |
| `[56]` | VTLBIDEn |
| `[55]` | EnIDCP128 |
| `[54]` | SRMASKEn |
| `[53]` | PFAREn |
| `[52]` | TWERR |
| `[51]` | TMEA |
| `[50]` | EnFPM |
| `[49]` | MECEn |
| `[48]` | GPF |
| `[47]` | D128En |
| `[46]` | AIEn |
| `[45]` | PIEn |
| `[44]` | SCTLR2En |
| `[43]` | TCR2En |
| `[42]` | RCWMASKEn |
| `[41]` | EnTP2 |
| `[40]` | TRNDR |
| `[39]` | GCSEn |
| `[38]` | HXEn |
| `[37]` | ADEn |
| `[36]` | EnAS0 |
| `[35]` | AMVOFFEN |
| `[34]` | RES0 |
| `[33:30]` | TWEDEL |
| `[29]` | TWEDEn |
| `[28]` | ECVEn |
| `[27]` | FGTEn |
| `[26]` | ATA |
| `[25]` | EnSCXT |
| `[24]` | RES0 |
| `[23]` | TID5 |
| `[22]` | TID3 |
| `[21]` | FIEN |
| `[20]` | NMEA |
| `[19]` | EASE |
| `[18]` | EEL2 |
| `[17]` | API |
| `[16]` | APK |
| `[15]` | TERR |
| `[14]` | TLOR |
| `[13]` | TWE |
| `[12]` | TWI |
| `[11]` | ST |
| `[10]` | RW |
| `[9]` | SIF |
| `[8]` | HCE |
| `[7]` | SMD |
| `[6]` | RES0 |
| `[5:4]` | RES1 |
| `[3]` | EA |
| `[2]` | FIQ |
| `[1]` | IRQ |
| `[0]` | NS |

#### Bit [63]

Reserved, **RES0**.

#### NSE, bit [62] when FEAT_RME is implemented

This field, evaluated with SCR_EL3.NS, selects the Security state of EL2 and lower Exception levels.

For a description of the values derived by evaluating NS and NSE together, see SCR_EL3.NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

The Effective value of this bit is 0.

Access to this field is ****RES0****.

#### HACDBSEn, bit [61] when FEAT_HACDBS is implemented

Enables access to the [HACDBSBR_EL2](AArch64-hacdbsbr_el2.md) and [HACDBSCONS_EL2](AArch64-hacdbscons_el2.md) registers at EL2.

| HACDBSEn | Meaning |
| --- | --- |
| 0b0 | EL2 accesses to the specified registers are trapped to EL3. |
| 0b1 | This control does not cause any instructions to be trapped. |

Traps are reported using EC syndrome value `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HDBSSEn, bit [60] when FEAT_HDBSS is implemented

Enables access to [HDBSSBR_EL2](AArch64-hdbssbr_el2.md) and [HDBSSPROD_EL2](AArch64-hdbssprod_el2.md) registers at EL2.

| HDBSSEn | Meaning |
| --- | --- |
| 0b0 | EL2 accesses to the specified registers are trapped to EL3. |
| 0b1 | This control does not cause any instructions to be trapped. |

Traps are reported using EC syndrome value `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FGTEn2, bit [59] when FEAT_FGT2 is implemented

Fine-Grained Traps Enable 2.

When EL2 is implemented, enables the traps to EL2 controlled by [HDFGRTR2_EL2](AArch64-hdfgrtr2_el2.md), [HDFGWTR2_EL2](AArch64-hdfgwtr2_el2.md), [HFGITR2_EL2](AArch64-hfgitr2_el2.md), [HFGRTR2_EL2](AArch64-hfgrtr2_el2.md), and [HFGWTR2_EL2](AArch64-hfgwtr2_el2.md), and controls access to those registers.

| FGTEn2 | Meaning |
| --- | --- |
| 0b0 | EL2 accesses to the specified registers are trapped to EL3. The values in these registers are treated as 0. |
| 0b1 | EL2 accesses to the specified registers are not trapped to EL3 by this mechanism. |

Traps caused by accesses to the fine-grained trap registers are reported using EC syndrome value `0x18` and its associated ISS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnDSE, bit [58] when FEAT_E3DSE is implemented

Enable for delegated SError exceptions pended by SCR_EL3.DSE.

| EnDSE | Meaning |
| --- | --- |
| 0b0 | Delegated SError exceptions pended by SCR_EL3.DSE are disabled. |
| 0b1 | Delegated SError exceptions pended by SCR_EL3.DSE are enabled. |

This field is ignored by the PE and treated as zero if SCR_EL3.EA is 0 and the Effective value of SCR_EL3.TMEA is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DSE, bit [57] when FEAT_E3DSE is implemented

Delegated SError exception for EL2, EL1, and EL0.

| DSE | Meaning |
| --- | --- |
| 0b0 | This mechanism is not making a delegated SError exception pending. |
| 0b1 | A delegated SError exception for EL2, EL1, and EL0 is pending because of this mechanism. |

When EL2 is implemented and enabled in the current Security state, delegated SError exceptions pended by this field are affected by [HCR_EL2](AArch64-hcr_el2.md).AMO and [HCRX_EL2](AArch64-hcrx_el2.md).TMEA.

Virtual SError exceptions pended by [HCR_EL2](AArch64-hcr_el2.md).VSE have priority over delegated SError exceptions pended by this field.

This field is ignored by the PE and treated as zero when SCR_EL3.EnDSE == 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VTLBIDEn, bit [56] when FEAT_TLBID is implemented

Enable EL2 access to [VTLBID\<n\>_EL2](AArch64-vtlbidn_el2.md) and [VTLBIDOS\<n\>_EL2](AArch64-vtlbidosn_el2.md) registers.

| VTLBIDEn | Meaning |
| --- | --- |
| 0b0 | EL2 accesses to [VTLBID\<n\>_EL2](AArch64-vtlbidn_el2.md) and [VTLBIDOS\<n\>_EL2](AArch64-vtlbidosn_el2.md) are trapped to EL3 using EC syndrome value `0x18`. The Effective values of [VTLBID\<n\>_EL2](AArch64-vtlbidn_el2.md) and [VTLBIDOS\<n\>_EL2](AArch64-vtlbidosn_el2.md) are zero. EL1 and EL2 accesses to [TLBIDIDR_EL1](AArch64-tlbididr_el1.md) are trapped to EL3 using EC syndrome value `0x18`. |
| 0b1 | EL2 accesses to [VTLBID\<n\>_EL2](AArch64-vtlbidn_el2.md) and [VTLBIDOS\<n\>_EL2](AArch64-vtlbidosn_el2.md) are not prevented by this control. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnIDCP128, bit [55] when FEAT_SYSREG128 is implemented

Enables access to **IMPLEMENTATION DEFINED** 128-bit System registers.

| EnIDCP128 | Meaning |
| --- | --- |
| 0b0 | Execution of MRRS and MSRR instructions at EL2, El1, and EL0 to the encodings reserved for **IMPLEMENTATION DEFINED** functionality are trapped to EL3 using EC syndrome value `0x14`, unless the access generates a higher priority exception.<br>Disables the functionality of the 128-bit **IMPLEMENTATION DEFINED** System registers that are accessible at EL3. |
| 0b1 | No accesses are trapped by this control. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SRMASKEn, bit [54] when FEAT_SRMASK is implemented

Enables access to the following MASK registers:

- [CPACRMASK_EL1](AArch64-cpacrmask_el1.md), and CPACRMASK_EL12.
- [SCTLRMASK_EL1](AArch64-sctlrmask_el1.md), and SCTLRMASK_EL12.
- [SCTLR2MASK_EL1](AArch64-sctlr2mask_el1.md), and SCTLR2MASK_EL12.
- [TCRMASK_EL1](AArch64-tcrmask_el1.md), and TCRMASK_EL12.
- [TCR2MASK_EL1](AArch64-tcr2mask_el1.md), and TCR2MASK_EL12.
- [ACTLRMASK_EL1](AArch64-actlrmask_el1.md) and ACTLRMASK_EL12, if they are implemented.
- [CPTRMASK_EL2](AArch64-cptrmask_el2.md).
- [SCTLRMASK_EL2](AArch64-sctlrmask_el2.md).
- [SCTLR2MASK_EL2](AArch64-sctlr2mask_el2.md).
- [TCRMASK_EL2](AArch64-tcrmask_el2.md).
- [TCR2MASK_EL2](AArch64-tcr2mask_el2.md).
- [ACTLRMASK_EL2](AArch64-actlrmask_el2.md), if it is implemented.

| SRMASKEn | Meaning |
| --- | --- |
| 0b0 | EL2 accesses to the specified registers are trapped to EL3. EL1 accesses to the specified EL1 registers are trapped to EL3.<br>The values in the registers are treated as 0. |
| 0b1 | No accesses are trapped by this control. |

Traps are reported using EC syndrome value `0x18`.

Traps generated by this control have a lower priority than traps generated by the [HCRX_EL2](AArch64-hcrx_el2.md).SRMASKEn, [HFGRTR2_EL2](AArch64-hfgrtr2_el2.md) and [HFGWTR2_EL2](AArch64-hfgwtr2_el2.md) controls.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PFAREn, bit [53] when FEAT_PFAR is implemented

Enable access to Physical Fault Address Registers. When disabled, accesses to Physical Fault Address Registers generate a trap to EL3.

| PFAREn | Meaning |
| --- | --- |
| 0b0 | Accesses of the specified Physical Fault Address Registers at EL2 and EL1 are trapped to EL3, unless the instruction generates a higher priority exception. |
| 0b1 | This control does not cause any instructions to be trapped. |

In AArch64 state, the instructions affected by this control are: `MRS` and `MSR` accesses to [PFAR_EL1](AArch64-pfar_el1.md), [PFAR_EL2](AArch64-pfar_el2.md), and PFAR_EL12.

Unless the instruction generates a higher priority exception, trapped instructions generate an exception to EL3.

Trapped instructions are reported using EC syndrome value `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TWERR, bit [52] when FEAT_RASv2 is implemented

Trap writes of Error Record registers. Enables a trap to EL3 on writes of Error Record registers.

| TWERR | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Writes of the specified Error Record registers at EL2 and EL1 are trapped to EL3, unless the instruction generates a higher priority exception. |

In AArch64 state, the instructions affected by this control are: `MSR` accesses to [ERRSELR_EL1](AArch64-errselr_el1.md), [ERXADDR_EL1](AArch64-erxaddr_el1.md), [ERXCTLR_EL1](AArch64-erxctlr_el1.md), [ERXMISC0_EL1](AArch64-erxmisc0_el1.md), [ERXMISC1_EL1](AArch64-erxmisc1_el1.md), [ERXMISC2_EL1](AArch64-erxmisc2_el1.md), [ERXMISC3_EL1](AArch64-erxmisc3_el1.md), and [ERXSTATUS_EL1](AArch64-erxstatus_el1.md).

In AArch32 state, the instructions affected by this control are: `MCR` accesses to [ERRSELR](AArch32-errselr.md), [ERXADDR](AArch32-erxaddr.md), [ERXADDR2](AArch32-erxaddr2.md), [ERXCTLR](AArch32-erxctlr.md), [ERXCTLR2](AArch32-erxctlr2.md), [ERXMISC0](AArch32-erxmisc0.md), [ERXMISC1](AArch32-erxmisc1.md), [ERXMISC2](AArch32-erxmisc2.md), [ERXMISC3](AArch32-erxmisc3.md), [ERXMISC4](AArch32-erxmisc4.md), [ERXMISC5](AArch32-erxmisc5.md), [ERXMISC6](AArch32-erxmisc6.md), [ERXMISC7](AArch32-erxmisc7.md), and [ERXSTATUS](AArch32-erxstatus.md).

Unless the instruction generates a higher priority exception, trapped instructions generate an exception to EL3.

Trapped AArch64 instructions are reported using EC syndrome value `0x18`.

Trapped AArch32 instructions are reported using EC syndrome value `0x03`.

Accessing this field has the following behavior:

- This field is permitted to be **RES0** if all of the following are true:
  - [ERRSELR_EL1](AArch64-errselr_el1.md) and all ERX* registers are implemented as **UNDEFINED** or RAZ/WI.
  - [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TMEA, bit [51] when FEAT_DoubleFault2 is implemented

Trap Masked External Aborts. Controls whether a masked error exception at a lower Exception level is taken to EL3.

| TMEA | Meaning |
| --- | --- |
| 0b0 | Synchronous External abort exceptions and SError exceptions at EL2, EL1, and EL0 are unaffected by this mechanism. That is, these exceptions are not taken to EL3 unless routed to EL3 by another control. |
| 0b1 | When executing at Exception levels below EL3, all of the following apply:<br>• When PSTATE.A is 1, synchronous External abort exceptions are taken to EL3, unless they are taken from EL1 or EL0 and routed to EL2 by another control.<br>• Masked physical SError exceptions are taken to EL3, unless they are taken from EL1 or EL0 and routed to EL2 by another control. |

This field has no effect on the routing of virtual or delegated SError exceptions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnFPM, bit [50] when FEAT_FPMR is implemented

Enables direct and indirect accesses to [FPMR](AArch64-fpmr.md) from EL2, EL1, and EL0.

When accesses to [FPMR](AArch64-fpmr.md) are disabled by this control:

- Direct accesses to [FPMR](AArch64-fpmr.md) from EL2, EL1, and EL0 are trapped to EL3 and reported with EC syndrome value `0x18`.
- Execution of FP8 data-processing instructions that indirectly access [FPMR](AArch64-fpmr.md) is **UNDEFINED** at EL2, EL1 and EL0.

| EnFPM | Meaning |
| --- | --- |
| 0b0 | Direct and indirect accesses to [FPMR](AArch64-fpmr.md) are disabled at EL2, EL1 and EL0. |
| 0b1 | This control does not cause any instructions to be trapped. |

Traps are not taken if there is a higher priority exception generated by the access.

If EL3 is not implemented, the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### MECEn, bit [49] when FEAT_MEC is implemented

Enables access to the following EL2 MECID registers, from EL2:

- [MECID_P0_EL2](AArch64-mecid_p0_el2.md).
- [MECID_A0_EL2](AArch64-mecid_a0_el2.md)
- [MECID_P1_EL2](AArch64-mecid_p1_el2.md)
- [MECID_A1_EL2](AArch64-mecid_a1_el2.md)
- [VMECID_P_EL2](AArch64-vmecid_p_el2.md)
- [VMECID_A_EL2](AArch64-vmecid_a_el2.md)

Accesses to these registers are trapped and reported using EC syndrome value `0x18`.

| MECEn | Meaning |
| --- | --- |
| 0b0 | EL2 accesses to any of the specified registers are trapped to EL3. The values of the specified registers are treated as 0 for all purposes other than direct reads or writes to the register from EL3. |
| 0b1 | This control does not cause any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### GPF, bit [48] when FEAT_RME is implemented

Controls the reporting of Granule protection faults at EL0, EL1 and EL2.

| GPF | Meaning |
| --- | --- |
| 0b0 | This control does not cause exceptions to be routed from EL0, EL1 or EL2 to EL3. |
| 0b1 | GPFs at EL0, EL1 and EL2 are routed to EL3 and reported as Granule Protection Check exceptions. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### D128En, bit [47] when FEAT_D128 is implemented

128-bit System Register trap control. Enables access to 128-bit System Registers using `MRRS`, `MSRR` instructions.

MRRS and MSRR accesses from EL1 and EL2 using AArch64 to the following registers are trapped and reported using EC syndrome value `0x14`:

- [TTBR0_EL1](AArch64-ttbr0_el1.md).
- [TTBR1_EL1](AArch64-ttbr1_el1.md).
- [RCWMASK_EL1](AArch64-rcwmask_el1.md), [RCWSMASK_EL1](AArch64-rcwsmask_el1.md).
- [PAR_EL1](AArch64-par_el1.md).

MRRS and MSRR accesses from EL2 using AArch64 to the following registers are trapped and reported using EC syndrome value `0x14`:

- [TTBR1_EL2](AArch64-ttbr1_el2.md) and accesses using the register name TTBR1_EL12.
- [TTBR0_EL2](AArch64-ttbr0_el2.md) and accesses using the register name TTBR0_EL12.
- [VTTBR_EL2](AArch64-vttbr_el2.md).

| D128En | Meaning |
| --- | --- |
| 0b0 | EL1 and EL2 accesses to the specified registers are disabled, and trapped to EL3. |
| 0b1 | This control does not cause any instructions to be trapped. |

Traps are not taken if there is a higher priority exception generated by the access.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### AIEn, bit [46] when FEAT_AIE is implemented

MAIR2_ELx, AMAIR2_ELx Register access trap control.

Accesses from EL1 and EL2 using AArch64 to the following registers are trapped and reported using EC syndrome value `0x18`:

- [AMAIR2_EL1](AArch64-amair2_el1.md).
- [MAIR2_EL1](AArch64-mair2_el1.md).

Accesses from EL2 using AArch64 to the following registers are trapped and reported using EC syndrome value `0x18`:

- [AMAIR2_EL2](AArch64-amair2_el2.md) and accesses using the register name AMAIR2_EL12.
- [MAIR2_EL2](AArch64-mair2_el2.md) and accesses using the register name MAIR2_EL12.

| AIEn | Meaning |
| --- | --- |
| 0b0 | EL1 and EL2 accesses to the specified registers are disabled, and trapped to EL3. The values in these registers are treated as 0. |
| 0b1 | This control does not cause any instructions to be trapped. |

Traps are not taken if there is a higher priority exception generated by the access.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PIEn, bit [45] when FEAT_S1PIE is implemented, or FEAT_S2PIE is implemented, or FEAT_S1POE is implemented, or FEAT_S2POE is implemented

Permission Indirection, Overlay Register access trap control. Enables access to Permission Indirection and Overlay registers.

Accesses from EL0, EL1 and EL2 using AArch64 to the following registers are trapped and reported using EC syndrome value `0x18`:

- [POR_EL0](AArch64-por_el0.md).

Accesses from EL1 and EL2 using AArch64 to the following registers are trapped and reported using EC syndrome value `0x18`:

- [PIRE0_EL1](AArch64-pire0_el1.md).
- [PIR_EL1](AArch64-pir_el1.md).
- [POR_EL1](AArch64-por_el1.md).
- [S2POR_EL1](AArch64-s2por_el1.md).

Accesses from EL2 using AArch64 to the following registers are trapped and reported using EC syndrome value `0x18`:

- [PIRE0_EL2](AArch64-pire0_el2.md) and accesses using the register name PIRE0_EL12.
- [PIR_EL2](AArch64-pir_el2.md) and accesses using the register name PIR_EL12.
- [POR_EL2](AArch64-por_el2.md) and accesses using the register name POR_EL12.
- [S2PIR_EL2](AArch64-s2pir_el2.md).

| PIEn | Meaning |
| --- | --- |
| 0b0 | EL0, EL1 and EL2 accesses to the specified registers are disabled, and trapped to EL3. |
| 0b1 | This control does not cause any instructions to be trapped. |

If this field is 0, it is **IMPLEMENTATION SPECIFIC** whether the values of the named registers are treated as zero.

Traps are not taken if there is a higher priority exception generated by the access.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SCTLR2En, bit [44] when FEAT_SCTLR2 is implemented

SCTLR2_ELx register trap control. Enables access to [SCTLR2_EL1](AArch64-sctlr2_el1.md) and [SCTLR2_EL2](AArch64-sctlr2_el2.md) registers.

| SCTLR2En | Meaning |
| --- | --- |
| 0b0 | EL1 and EL2 accesses to [SCTLR2_EL1](AArch64-sctlr2_el1.md) and [SCTLR2_EL2](AArch64-sctlr2_el2.md) registers are disabled, and trapped to EL3. The values in these registers are treated as 0. |
| 0b1 | This control does not cause any instructions to be trapped. |

Traps are reported using EC syndrome value `0x18`.

Traps are not taken if there is a higher priority exception generated by the access.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TCR2En, bit [43] when FEAT_TCR2 is implemented

TCR2_ELx register trap control. Enables access to [TCR2_EL1](AArch64-tcr2_el1.md) and [TCR2_EL2](AArch64-tcr2_el2.md) registers.

| TCR2En | Meaning |
| --- | --- |
| 0b0 | EL1 and EL2 accesses to [TCR2_EL1](AArch64-tcr2_el1.md) and [TCR2_EL2](AArch64-tcr2_el2.md) registers are disabled, and trapped to EL3. The values in these registers are treated as 0. |
| 0b1 | This control does not cause any instructions to be trapped. |

Traps are reported using EC syndrome value `0x18`.

Traps are not taken if there is a higher priority exception generated by the access.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### RCWMASKEn, bit [42] when FEAT_THE is implemented

RCW and RCWS Mask register trap control. Enables access to [RCWMASK_EL1](AArch64-rcwmask_el1.md), [RCWSMASK_EL1](AArch64-rcwsmask_el1.md).

| RCWMASKEn | Meaning |
| --- | --- |
| 0b0 | EL1 and EL2 accesses to [RCWMASK_EL1](AArch64-rcwmask_el1.md) and [RCWSMASK_EL1](AArch64-rcwsmask_el1.md) registers are disabled, and trapped to EL3. |
| 0b1 | This control does not cause any instructions to be trapped. |

Traps for `MRS`, `MSR` access are reported using EC syndrome value `0x18`.

Traps for `MRRS`, `MSRR` access are reported using EC syndrome value `0x14`.

Traps are not taken if there is a higher priority exception generated by the access.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnTP2, bit [41] when FEAT_SME is implemented

Traps instructions executed at EL2, EL1, and EL0 that access [TPIDR2_EL0](AArch64-tpidr2_el0.md) to EL3. The exception is reported using EC syndrome value `0x18`.

| EnTP2 | Meaning |
| --- | --- |
| 0b0 | This control causes execution of these instructions at EL2, EL1, and EL0 to be trapped. |
| 0b1 | This control does not cause execution of any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TRNDR, bit [40] when FEAT_RNG_TRAP is implemented

Controls trapping of reads of [RNDR](AArch64-rndr.md) and [RNDRRS](AArch64-rndrrs.md). The exception is reported using EC syndrome value `0x18`.

| TRNDR | Meaning |
| --- | --- |
| 0b0 | This control does not cause [RNDR](AArch64-rndr.md) and [RNDRRS](AArch64-rndrrs.md) to be trapped.<br>When FEAT_RNG is implemented:<br>• [ID_AA64ISAR0_EL1](AArch64-id_aa64isar0_el1.md).RNDR returns the value `0b0001`.<br>When FEAT_RNG is not implemented:<br>• [ID_AA64ISAR0_EL1](AArch64-id_aa64isar0_el1.md).RNDR returns the value `0b0000`.<br>• MRS reads of [RNDR](AArch64-rndr.md) and [RNDRRS](AArch64-rndrrs.md) are **UNDEFINED**. |
| 0b1 | [ID_AA64ISAR0_EL1](AArch64-id_aa64isar0_el1.md).RNDR returns the value `0b0001`.<br>Any attempt to read [RNDR](AArch64-rndr.md) or [RNDRRS](AArch64-rndrrs.md) is trapped to EL3. |

When FEAT_RNG is not implemented, Arm recommends that SCR_EL3.TRNDR is initialized before entering Exception levels below EL3 and not subsequently changed.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### GCSEn, bit [39] when FEAT_GCS is implemented

Guarded Control Stack enable. Controls access to the Guarded Control Stack registers from EL2, EL1, and EL0, and controls whether the Guarded Control Stack is enabled.

The Guarded Control Stack registers trapped by this mechanism are:

- [GCSCRE0_EL1](AArch64-gcscre0_el1.md).
- [GCSCR_EL1](AArch64-gcscr_el1.md).
- [GCSCR_EL2](AArch64-gcscr_el2.md).
- GCSCR_EL12.
- [GCSPR_EL0](AArch64-gcspr_el0.md).
- [GCSPR_EL1](AArch64-gcspr_el1.md).
- [GCSPR_EL2](AArch64-gcspr_el2.md).
- GCSPR_EL12.

| GCSEn | Meaning |
| --- | --- |
| 0b0 | Trap read and write accesses to all Guarded Control Stack registers to EL3. All Guarded Control Stack behavior is disabled at EL2, EL1, and EL0. |
| 0b1 | This control does not cause any instructions to be trapped, and does not disable Guarded Control Stack behavior at EL2, EL1, or EL0. |

Traps are reported using EC syndrome value `0x18`.

Traps are not taken if there is a higher priority exception generated by the access.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HXEn, bit [38] when FEAT_HCX is implemented

Enables access to the [HCRX_EL2](AArch64-hcrx_el2.md) register at EL2 from EL3.

| HXEn | Meaning |
| --- | --- |
| 0b0 | Accesses at EL2 to [HCRX_EL2](AArch64-hcrx_el2.md) are trapped to EL3. |
| 0b1 | This control does not cause any instructions to be trapped. |

When EL3 is not implemented, the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ADEn, bit [37] when FEAT_LS64_ACCDATA is implemented

Enables access to the [ACCDATA_EL1](AArch64-accdata_el1.md) register at EL1 and EL2.

| ADEn | Meaning |
| --- | --- |
| 0b0 | Accesses to [ACCDATA_EL1](AArch64-accdata_el1.md) at EL1 and EL2 are trapped to EL3, unless the accesses are trapped to EL2 by the EL2 fine-grained trap. |
| 0b1 | This control does not cause accesses to [ACCDATA_EL1](AArch64-accdata_el1.md) to be trapped. |

If the [HFGWTR_EL2](AArch64-hfgwtr_el2.md).nACCDATA_EL1 or [HFGRTR_EL2](AArch64-hfgrtr_el2.md).nACCDATA_EL1 traps are enabled, they take priority over this trap.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnAS0, bit [36] when FEAT_LS64_ACCDATA is implemented

Traps execution of the following instructions at EL0, EL1, or EL2 to EL3:

- `ST64BV0`.
- If FEAT_LSC64B is implemented, `STL64BV0`.

| EnAS0 | Meaning |
| --- | --- |
| 0b0 | EL0 execution of the specified instructions are trapped to EL3, unless they are trapped to EL1 by [SCTLR_EL1](AArch64-sctlr_el1.md).EnAS0, or to EL2 by either [HCRX_EL2](AArch64-hcrx_el2.md).EnAS0 or [SCTLR_EL2](AArch64-sctlr_el2.md).EnAS0.<br>EL1 execution of the specified instructions are trapped to EL3, unless they are trapped to EL2 by [HCRX_EL2](AArch64-hcrx_el2.md).EnAS0.<br>EL2 execution of the specified instructions are trapped to EL3. |
| 0b1 | This control does not cause any instructions to be trapped. |

A trap of an `ST64BV0` instruction is reported using EC syndrome value `0x0A`, with an ISS code of `0x0000001`.

A trap of an `STL64BV0` instruction is reported using EC syndrome value `0x0A`, with an ISS code of `0x0000007`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### AMVOFFEN, bit [35] when FEAT_AMUv1p1 is implemented

Activity Monitors Virtual Offsets Enable.

| AMVOFFEN | Meaning |
| --- | --- |
| 0b0 | Accesses to [AMEVCNTVOFF0\<n\>_EL2](AArch64-amevcntvoff0n_el2.md) and [AMEVCNTVOFF1\<n\>_EL2](AArch64-amevcntvoff1n_el2.md) at EL2 are trapped to EL3. Indirect reads of the virtual offset registers are zero. |
| 0b1 | Accesses to [AMEVCNTVOFF0\<n\>_EL2](AArch64-amevcntvoff0n_el2.md) and [AMEVCNTVOFF1\<n\>_EL2](AArch64-amevcntvoff1n_el2.md) are not affected by this field. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [34]

Reserved, **RES0**.

#### TWEDEL, bits [33:30] when FEAT_TWED is implemented

TWE Delay. A 4-bit unsigned number that, when SCR_EL3.TWEDEn is 1, encodes the minimum delay in taking a trap of WFE* caused by SCR_EL3.TWE as 2<sup>(TWEDEL + 8)</sup> cycles.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TWEDEn, bit [29] when FEAT_TWED is implemented

TWE Delay Enable. Enables a configurable delayed trap of the WFE* instruction caused by SCR_EL3.TWE.

Traps are reported using EC syndrome value `0x01`.

| TWEDEn | Meaning |
| --- | --- |
| 0b0 | The delay for taking the trap is **IMPLEMENTATION DEFINED**. |
| 0b1 | The delay for taking the trap is at least the number of cycles defined in SCR_EL3.TWEDEL. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ECVEn, bit [28] when FEAT_ECV_POFF is implemented

ECV Enable. Enables access to the [CNTPOFF_EL2](AArch64-cntpoff_el2.md) register.

| ECVEn | Meaning |
| --- | --- |
| 0b0 | EL2 accesses to [CNTPOFF_EL2](AArch64-cntpoff_el2.md) are trapped to EL3, and the value of [CNTPOFF_EL2](AArch64-cntpoff_el2.md) is treated as 0 for all purposes other than direct reads or writes to the register from EL3. |
| 0b1 | EL2 accesses to [CNTPOFF_EL2](AArch64-cntpoff_el2.md) are not trapped to EL3 by this mechanism. |

When FEAT_ECV_POFF is not implemented, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FGTEn, bit [27] when FEAT_FGT is implemented

Fine-Grained Traps Enable. When EL2 is implemented, enables the traps to EL2 controlled by [HAFGRTR_EL2](AArch64-hafgrtr_el2.md), [HDFGRTR_EL2](AArch64-hdfgrtr_el2.md), [HDFGWTR_EL2](AArch64-hdfgwtr_el2.md), [HFGRTR_EL2](AArch64-hfgrtr_el2.md), [HFGITR_EL2](AArch64-hfgitr_el2.md), and [HFGWTR_EL2](AArch64-hfgwtr_el2.md), and controls access to those registers.

> If EL2 is not implemented but EL3 is implemented, FEAT_FGT implements the [MDCR_EL3](AArch64-mdcr_el3.md).TDCC traps.

| FGTEn | Meaning |
| --- | --- |
| 0b0 | EL2 accesses to [HAFGRTR_EL2](AArch64-hafgrtr_el2.md), [HDFGRTR_EL2](AArch64-hdfgrtr_el2.md), [HDFGWTR_EL2](AArch64-hdfgwtr_el2.md), [HFGRTR_EL2](AArch64-hfgrtr_el2.md), [HFGITR_EL2](AArch64-hfgitr_el2.md) and [HFGWTR_EL2](AArch64-hfgwtr_el2.md) registers are trapped to EL3, and the traps to EL2 controlled by those registers are disabled. |
| 0b1 | EL2 accesses to [HAFGRTR_EL2](AArch64-hafgrtr_el2.md), [HDFGRTR_EL2](AArch64-hdfgrtr_el2.md), [HDFGWTR_EL2](AArch64-hdfgwtr_el2.md), [HFGRTR_EL2](AArch64-hfgrtr_el2.md), [HFGITR_EL2](AArch64-hfgitr_el2.md) and [HFGWTR_EL2](AArch64-hfgwtr_el2.md) registers are not trapped to EL3 by this mechanism. |

Traps caused by accesses to the fine-grained trap registers are reported using EC syndrome value `0x18` and its associated ISS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ATA, bit [26] when FEAT_MTE2 is implemented

Memory tagging enable override:

- Overrides enabling of Memory tagging at EL2, EL1 and EL0.
- If disabled by this control and not trapped to EL2, accesses to the following registers at EL1 and EL2 are trapped to EL3 and reported using EC syndrome value `0x18`:
  - [GCR_EL1](AArch64-gcr_el1.md).
  - [RGSR_EL1](AArch64-rgsr_el1.md).
  - [TFSRE0_EL1](AArch64-tfsre0_el1.md).
  - [TFSR_EL1](AArch64-tfsr_el1.md).
  - [TFSR_EL2](AArch64-tfsr_el2.md).
  - Accesses with the register name TFSR_EL12 that are not **UNDEFINED**.

| ATA | Meaning |
| --- | --- |
| 0b0 | Disables the use of Memory tagging at EL2, EL1 and EL0.<br>The specified registers are trapped to EL3 unless trapped to a lower Exception level. |
| 0b1 | This field does not disable the use of Memory tagging at EL2, EL1 and EL0.<br>The field does not trap the specified registers to EL3. |

When EL3 is not implemented, the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnSCXT, bit [25] when FEAT_CSV2_2 is implemented or FEAT_CSV2_1p2 is implemented

Enables access to the [SCXTNUM_EL2](AArch64-scxtnum_el2.md), [SCXTNUM_EL1](AArch64-scxtnum_el1.md), and [SCXTNUM_EL0](AArch64-scxtnum_el0.md) registers.

| EnSCXT | Meaning |
| --- | --- |
| 0b0 | Accesses at EL0, EL1 and EL2 to [SCXTNUM_EL0](AArch64-scxtnum_el0.md), [SCXTNUM_EL1](AArch64-scxtnum_el1.md), or [SCXTNUM_EL2](AArch64-scxtnum_el2.md) registers are trapped to EL3 if they are not trapped by a higher priority exception, and the values of these registers are treated as 0. |
| 0b1 | This control does not cause any accesses to be trapped, or register values to be treated as 0. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [24]

Reserved, **RES0**.

#### TID5, bit [23] when FEAT_IDTE3 is implemented and FEAT_MTE2 is implemented

Trap ID group 5. EL2 and EL1 reads of the group 5 ID register [GMID_EL1](AArch64-gmid_el1.md) are trapped to EL3, reported using EC syndrome value `0x18`, unless the instruction generates a higher priority exception.

| TID5 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | The specified EL2 accesses to ID group 5 registers are trapped to EL3. When EL2 is not enabled in the current Security state, or when [HCR_EL2](AArch64-hcr_el2.md).TID5 is 0, EL1 read accesses to the specified registers are trapped to EL3. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TID3, bit [22] when FEAT_IDTE3 is implemented

Trap ID group 3. EL2 and EL1 reads of the following group 3 registers are trapped to EL3, reported using EC syndrome value `0x18`, unless the instruction generates a higher priority exception:

- [ID_PFR0_EL1](AArch64-id_pfr0_el1.md), [ID_PFR1_EL1](AArch64-id_pfr1_el1.md), [ID_DFR0_EL1](AArch64-id_dfr0_el1.md), [ID_AFR0_EL1](AArch64-id_afr0_el1.md), [ID_MMFR0_EL1](AArch64-id_mmfr0_el1.md), [ID_MMFR1_EL1](AArch64-id_mmfr1_el1.md), [ID_MMFR2_EL1](AArch64-id_mmfr2_el1.md), [ID_MMFR3_EL1](AArch64-id_mmfr3_el1.md), [ID_ISAR0_EL1](AArch64-id_isar0_el1.md), [ID_ISAR1_EL1](AArch64-id_isar1_el1.md), [ID_ISAR2_EL1](AArch64-id_isar2_el1.md), [ID_ISAR3_EL1](AArch64-id_isar3_el1.md), [ID_ISAR4_EL1](AArch64-id_isar4_el1.md), [ID_ISAR5_EL1](AArch64-id_isar5_el1.md), [MVFR0_EL1](AArch64-mvfr0_el1.md), [MVFR1_EL1](AArch64-mvfr1_el1.md), and [MVFR2_EL1](AArch64-mvfr2_el1.md).
- [ID_AA64PFR0_EL1](AArch64-id_aa64pfr0_el1.md), [ID_AA64PFR1_EL1](AArch64-id_aa64pfr1_el1.md), [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md), [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md), [ID_AA64ISAR0_EL1](AArch64-id_aa64isar0_el1.md), [ID_AA64ISAR1_EL1](AArch64-id_aa64isar1_el1.md), [ID_AA64MMFR0_EL1](AArch64-id_aa64mmfr0_el1.md), [ID_AA64MMFR1_EL1](AArch64-id_aa64mmfr1_el1.md), [ID_AA64AFR0_EL1](AArch64-id_aa64afr0_el1.md), and [ID_AA64AFR1_EL1](AArch64-id_aa64afr1_el1.md).
- [ID_PFR2_EL1](AArch64-id_pfr2_el1.md), and [ID_MMFR4_EL1](AArch64-id_mmfr4_el1.md).
- [ID_MMFR5_EL1](AArch64-id_mmfr5_el1.md).
- [ID_AA64MMFR3_EL1](AArch64-id_aa64mmfr3_el1.md).
- [ID_AA64MMFR4_EL1](AArch64-id_aa64mmfr4_el1.md).
- [ID_AA64PFR2_EL1](AArch64-id_aa64pfr2_el1.md).
- [ID_AA64MMFR2_EL1](AArch64-id_aa64mmfr2_el1.md) and [ID_ISAR6_EL1](AArch64-id_isar6_el1.md).
- [ID_DFR1_EL1](AArch64-id_dfr1_el1.md).
- [ID_AA64DFR2_EL1](AArch64-id_aa64dfr2_el1.md).
- [ID_AA64ZFR0_EL1](AArch64-id_aa64zfr0_el1.md).
- [ID_AA64SMFR0_EL1](AArch64-id_aa64smfr0_el1.md).
- [ID_AA64FPFR0_EL1](AArch64-id_aa64fpfr0_el1.md).
- [ID_AA64ISAR2_EL1](AArch64-id_aa64isar2_el1.md).
- [ID_AA64ISAR3_EL1](AArch64-id_aa64isar3_el1.md).
- This field traps all MRS accesses to registers in the following range that are not already mentioned in this field description: op0 == 3, op1 == 0, CRn == 0, CRm == {2-7}, op2 == {0-7}.

| TID3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | The specified EL2 read accesses to ID group 3 registers are trapped to EL3. When EL2 is not enabled in the current Security state, or when [HCR_EL2](AArch64-hcr_el2.md).TID3 is 0, EL1 read accesses to the specified registers are trapped to EL3. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FIEN, bit [21] when FEAT_RASv1p1 is implemented

Fault Injection enable. Trap accesses to the registers [ERXPFGCDN_EL1](AArch64-erxpfgcdn_el1.md), [ERXPFGCTL_EL1](AArch64-erxpfgctl_el1.md), and [ERXPFGF_EL1](AArch64-erxpfgf_el1.md) from EL1 and EL2 to EL3, reported using EC syndrome value `0x18`.

| FIEN | Meaning |
| --- | --- |
| 0b0 | Accesses to the specified registers from EL1 and EL2 generate a Trap exception to EL3. |
| 0b1 | This control does not cause any instructions to be trapped. |

If EL3 is not implemented, the Effective value of SCR_EL3.FIEN is 1.

If [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is zero, meaning no error records are implemented, or no error record accessible using System registers is owned by a node that implements the RAS Common Fault Injection Model Extension, then this bit might be **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NMEA, bit [20] when FEAT_DoubleFault is implemented

Non-maskable External Aborts. Controls whether PSTATE.A masks SError exceptions at EL3.

| NMEA | Meaning |
| --- | --- |
| 0b0 | SError exceptions are not taken at EL3 if PSTATE.A == 1. |
| 0b1 | SError exceptions are taken at EL3 regardless of the value of PSTATE.A. |

This field is ignored by the PE and treated as zero when all of the following are true:

- FEAT_DoubleFault2 is not implemented.
- SCR_EL3.EA is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### EASE, bit [19] when FEAT_DoubleFault is implemented

External aborts to SError exception vector.

| EASE | Meaning |
| --- | --- |
| 0b0 | Synchronous External abort exceptions taken to EL3 are taken to the appropriate synchronous exception vector offset from [VBAR_EL3](AArch64-vbar_el3.md). |
| 0b1 | Synchronous External abort exceptions taken to EL3 are taken to the appropriate SError exception vector offset from [VBAR_EL3](AArch64-vbar_el3.md). |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### EEL2, bit [18] when FEAT_SEL2 is implemented

Secure EL2 Enable.

| EEL2 | Meaning |
| --- | --- |
| 0b0 | All behaviors associated with Secure EL2 are disabled. All registers, including timer registers, defined by FEAT_SEL2 are **UNDEFINED**, and those timers are disabled. |
| 0b1 | All behaviors associated with Secure EL2 are enabled. |

When the value of this bit is 1, then:

- When SCR_EL3.NS == 0, the SCR_EL3.RW bit is treated as 1 for all purposes other than reading or writing the register.
- If Secure EL1 is using AArch32, then any of the following operations, executed in Secure EL1, is trapped to Secure EL2, using EC syndrome value `0x03` :
  - A read or write of the [SCR](AArch32-scr.md).
  - A read or write of the [NSACR](AArch32-nsacr.md).
  - A read or write of the [MVBAR](AArch32-mvbar.md).
  - A read or write of the [SDCR](AArch32-sdcr.md).
  - Execution of an ATS12NSO** instruction.
- If Secure EL1 is using AArch32, then any of the following operations, executed in Secure EL1, is trapped to Secure EL2 using EC syndrome value `0x00` :
  - Execution of an SRS instruction that uses R13_mon.
  - Execution of an MRS (Banked register) or MSR (Banked register) instruction that would access [SPSR_mon](AArch32-spsr_mon.md), R13_mon, or R14_mon.

> If the Effective value of SCR_EL3.EEL2 is 0, then these operations executed in Secure EL1 using AArch32 are trapped to EL3.

A Secure only implementation that does not implement EL3 but implements EL2, behaves as if SCR_EL3.EEL2 == 1.

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### API, bit [17] when FEAT_PAuth is implemented

Controls the use of the following instructions related to Pointer Authentication.

- PACGA.
- AUTDA, AUTDB, AUTDZA, AUTDZB, AUTIA, AUTIA1716, AUTIASP, AUTIAZ, AUTIB, AUTIB1716, AUTIBSP, AUTIBZ, AUTIZA, AUTIZB, PACDA, PACDB, PACDZA, PACDZB, PACIA, PACIA1716, PACIASP, PACIAZ, PACIB, PACIB1716, PACIBSP, PACIBZ, PACIZA, PACIZB, RETAA, RETAB, BRAA, BRAB, BLRAA, BLRAB, BRAAZ, BRABZ, BLRAAZ, BLRABZ, ERETAA, ERETAB, LDRAA and LDRAB, when any of the following are true:
  - In EL0, when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and the associated [SCTLR_EL1](AArch64-sctlr_el1.md).En\<N\>\<M\> == 1.
  - In EL0, when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, and the associated [SCTLR_EL2](AArch64-sctlr_el2.md).En\<N\>\<M\> == 1.
  - In EL1, when the associated [SCTLR_EL1](AArch64-sctlr_el1.md).En\<N\>\<M\> == 1.
  - In EL2, when the associated [SCTLR_EL2](AArch64-sctlr_el2.md).En\<N\>\<M\> == 1.
- When FEAT_PAuth_LR is implemented, AUTIASPPC, AUTIASPPCR, AUTIA171615, AUTIBSPPC, AUTIBSPPCR, AUTIB171615, PACIASPPC, PACNBIASPPC, PACIA171615, PACIBSPPC, PACNBIBSPPC, PACIB171615, RETAASPPC, RETAASPPCR, RETABSPPC, RETABSPPCR, when any of the following are true:
  - In EL0, when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and the associated [SCTLR_EL1](AArch64-sctlr_el1.md).En\<N\>\<M\> == 1.
  - In EL0, when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, and the associated [SCTLR_EL2](AArch64-sctlr_el2.md).En\<N\>\<M\> == 1.
  - In EL1, when the associated [SCTLR_EL1](AArch64-sctlr_el1.md).En\<N\>\<M\> == 1.
  - In EL2, when the associated [SCTLR_EL2](AArch64-sctlr_el2.md).En\<N\>\<M\> == 1.

| API | Meaning |
| --- | --- |
| 0b0 | The specified instructions are trapped to EL3, when the instructions are enabled, unless they are trapped to EL2 as a result of the higher priority [HCR_EL2](AArch64-hcr_el2.md).API trap. |
| 0b1 | This control does not cause any instructions to be trapped. |

Traps are reported using EC syndrome value `0x09`.

An instruction is trapped only if Pointer Authentication is enabled for that instruction, for more information, see 'PAC generation and verification keys'.

> If FEAT_PAuth is implemented but EL3 is not implemented, the system behaves as if this bit is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### APK, bit [16] when FEAT_PAuth is implemented

Trap registers holding "key" values for Pointer Authentication. Traps accesses to the following registers, using EC syndrome value `0x18`, from EL1 or EL2 to EL3 unless they are trapped to EL2 as a result of the HCR_EL2.APK bit or other traps:

- [APIAKeyLo_EL1](AArch64-apiakeylo_el1.md), [APIAKeyHi_EL1](AArch64-apiakeyhi_el1.md), [APIBKeyLo_EL1](AArch64-apibkeylo_el1.md), [APIBKeyHi_EL1](AArch64-apibkeyhi_el1.md).
- [APDAKeyLo_EL1](AArch64-apdakeylo_el1.md), [APDAKeyHi_EL1](AArch64-apdakeyhi_el1.md), [APDBKeyLo_EL1](AArch64-apdbkeylo_el1.md), [APDBKeyHi_EL1](AArch64-apdbkeyhi_el1.md).
- [APGAKeyLo_EL1](AArch64-apgakeylo_el1.md), and [APGAKeyHi_EL1](AArch64-apgakeyhi_el1.md).

| APK | Meaning |
| --- | --- |
| 0b0 | Access to the registers holding "key" values for pointer authentication from EL1 or EL2 are trapped to EL3 unless they are trapped to EL2 as a result of the [HCR_EL2](AArch64-hcr_el2.md).APK bit or other traps. |
| 0b1 | This control does not cause any instructions to be trapped. |

For more information, see 'PAC generation and verification keys'.

> If FEAT_PAuth is implemented but EL3 is not implemented, the system behaves as if this bit is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TERR, bit [15] when FEAT_RAS is implemented

Trap accesses of Error Record registers. Enables a trap to EL3 on accesses of Error Record registers.

| TERR | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Accesses of the specified Error Record registers at EL2 and EL1 are trapped to EL3, unless the instruction generates a higher priority exception. |

In AArch64 state, the instructions affected by this control are:

- `MRS` and `MSR` accesses to [ERRSELR_EL1](AArch64-errselr_el1.md), [ERXADDR_EL1](AArch64-erxaddr_el1.md), [ERXCTLR_EL1](AArch64-erxctlr_el1.md), [ERXMISC0_EL1](AArch64-erxmisc0_el1.md), [ERXMISC1_EL1](AArch64-erxmisc1_el1.md), and [ERXSTATUS_EL1](AArch64-erxstatus_el1.md).
- `MRS` accesses to [ERRIDR_EL1](AArch64-erridr_el1.md) and [ERXFR_EL1](AArch64-erxfr_el1.md).
- If FEAT_RASv1p1 is implemented, `MRS` and `MSR` accesses to [ERXMISC2_EL1](AArch64-erxmisc2_el1.md) and [ERXMISC3_EL1](AArch64-erxmisc3_el1.md).
- If FEAT_RASv2 is implemented, `MRS` accesses to [ERXGSR_EL1](AArch64-erxgsr_el1.md).

In AArch32 state, the instructions affected by this control are:

- `MRC` and `MCR` accesses to [ERRSELR](AArch32-errselr.md), [ERXADDR](AArch32-erxaddr.md), [ERXADDR2](AArch32-erxaddr2.md), [ERXCTLR](AArch32-erxctlr.md), [ERXCTLR2](AArch32-erxctlr2.md), [ERXMISC0](AArch32-erxmisc0.md), [ERXMISC1](AArch32-erxmisc1.md), [ERXMISC2](AArch32-erxmisc2.md), [ERXMISC3](AArch32-erxmisc3.md), and [ERXSTATUS](AArch32-erxstatus.md).
- `MRC` accesses to [ERRIDR](AArch32-erridr.md), [ERXFR](AArch32-erxfr.md), and [ERXFR2](AArch32-erxfr2.md).
- If FEAT_RASv1p1 is implemented, `MRC` and `MCR` accesses to [ERXMISC4](AArch32-erxmisc4.md), [ERXMISC5](AArch32-erxmisc5.md), [ERXMISC6](AArch32-erxmisc6.md), and [ERXMISC7](AArch32-erxmisc7.md).

Unless the instruction generates a higher priority exception, trapped instructions generate an exception to EL3.

Trapped AArch64 instructions are reported using EC syndrome value `0x18`.

Trapped AArch32 instructions are reported using EC syndrome value `0x03`.

Accessing this field has the following behavior:

- This field is permitted to be **RES0** if all of the following are true:
  - [ERRSELR_EL1](AArch64-errselr_el1.md) and all ERX* registers are implemented as **UNDEFINED** or RAZ/WI.
  - [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLOR, bit [14] when FEAT_LOR is implemented

Trap LOR registers. Traps Non-secure and Realm accesses to the [LORSA_EL1](AArch64-lorsa_el1.md), [LOREA_EL1](AArch64-lorea_el1.md), [LORN_EL1](AArch64-lorn_el1.md), [LORC_EL1](AArch64-lorc_el1.md), and [LORID_EL1](AArch64-lorid_el1.md) registers from EL1 and EL2 to EL3, unless the access has been trapped to EL2.

| TLOR | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Non-secure and Realm EL1 and EL2 accesses to the LOR registers that are not **UNDEFINED** are trapped to EL3, unless it is trapped by [HCR_EL2](AArch64-hcr_el2.md).TLOR. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TWE, bit [13]

Traps EL2, EL1, and EL0 execution of WFE instructions to EL3, from any Security state and both Execution states, reported using EC syndrome value `0x01`.

When FEAT_WFxT is implemented, this trap also applies to the WFET instruction.

| TWE | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Any attempt to execute a WFE instruction at any Exception level lower than EL3 is trapped to EL3, if the instruction would otherwise have caused the PE to enter a low-power state and it is not trapped by [SCTLR](AArch32-sctlr.md).nTWE, [HCR](AArch32-hcr.md).TWE, [SCTLR_EL1](AArch64-sctlr_el1.md).nTWE, [SCTLR_EL2](AArch64-sctlr_el2.md).nTWE, or [HCR_EL2](AArch64-hcr_el2.md).TWE. |

In AArch32 state, the attempted execution of a conditional WFE instruction is only trapped if the instruction passes its condition code check.

> Since a WFE or WFI can complete at any time, even without a Wakeup event, the traps on WFE of WFI are not guaranteed to be taken, even if the WFE or WFI is executed when there is no Wakeup event. The only guarantee is that if the instruction does not complete in finite time in the absence of a Wakeup event, the trap will be taken.

For more information about when WFE instructions can cause the PE to enter a low-power state, see 'Wait for Event mechanism and Send event'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### TWI, bit [12]

Traps EL2, EL1, and EL0 execution of WFI instructions to EL3, from any Security state and both Execution states, reported using EC syndrome value `0x01`.

When FEAT_WFxT is implemented, this trap also applies to the WFIT instruction.

| TWI | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Any attempt to execute a WFI instruction at any Exception level lower than EL3 is trapped to EL3, if the instruction would otherwise have caused the PE to enter a low-power state and it is not trapped by [SCTLR](AArch32-sctlr.md).nTWI, [HCR](AArch32-hcr.md).TWI, [SCTLR_EL1](AArch64-sctlr_el1.md).nTWI, [SCTLR_EL2](AArch64-sctlr_el2.md).nTWI, or [HCR_EL2](AArch64-hcr_el2.md).TWI. |

In AArch32 state, the attempted execution of a conditional WFI instruction is only trapped if the instruction passes its condition code check.

> Since a WFE or WFI can complete at any time, even without a Wakeup event, the traps on WFE of WFI are not guaranteed to be taken, even if the WFE or WFI is executed when there is no Wakeup event. The only guarantee is that if the instruction does not complete in finite time in the absence of a Wakeup event, the trap will be taken.

For more information about when WFI instructions can cause the PE to enter a low-power state, see 'Wait for Interrupt'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ST, bit [11]

Traps Secure EL1 accesses to the Counter-timer Physical Secure timer registers to EL3, from AArch64 state only, reported using EC syndrome value `0x18`.

| ST | Meaning |
| --- | --- |
| 0b0 | Secure EL1 using AArch64 accesses to the [CNTPS_TVAL_EL1](AArch64-cntps_tval_el1.md), [CNTPS_CTL_EL1](AArch64-cntps_ctl_el1.md), and [CNTPS_CVAL_EL1](AArch64-cntps_cval_el1.md) are trapped to EL3 when Secure EL2 is disabled. If Secure EL2 is enabled, the behavior is as if the value of this field was 1. |
| 0b1 | This control does not cause any instructions to be trapped. |

> Accesses to the Counter-timer Physical Secure timer registers are always enabled at EL3. These registers are not accessible at EL0.

When FEAT_RME is implemented and Secure state is not implemented, this bit is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### RW, bit [10] when FEAT_AA32EL1 is implemented

Execution state control for Exception levels lower than EL3.

| RW | Meaning |
| --- | --- |
| 0b0 | All Exception levels lower than EL3 are using AArch32. |
| 0b1 | The next lower Exception level is using AArch64:<br>• If EL2 is implemented and enabled in the Security state determined by SCR_EL3.{NSE,NS}, then EL2 is using AArch64 and EL2 controls the Execution state for EL1.<br>• If EL2 is not implemented or EL2 is disabled in the Security state determined by SCR_EL3.{NSE,NS}, then EL1 is using AArch64.<br>When executing at EL0, if the next higher Exception level is using AArch64, then the Execution state is determined by PSTATE.nRW. Otherwise, EL0 uses AArch32. |

If any of the following apply, then the Effective value of this bit is 1:

- EL2 is implemented and does not support AArch32, and SCR_EL3.NS is 1.
- The Effective value of SCR_EL3.{EEL2,NS} is {1,0}.

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAO/WI.

#### SIF, bit [9]

Secure instruction fetch. When the PE is in Secure state, this bit disables instruction execution from memory marked in the first stage of translation as being Non-secure.

| SIF | Meaning |
| --- | --- |
| 0b0 | Secure state instruction execution from memory marked in the first stage of translation as being Non-secure is permitted. |
| 0b1 | Secure state instruction execution from memory marked in the first stage of translation as being Non-secure is not permitted. |

When FEAT_RME is implemented and Secure state is not implemented, this bit is **RES0**.

When FEAT_PAN3 is implemented, it is **IMPLEMENTATION DEFINED** whether SCR_EL3.SIF is also used to determine instruction access permission for the purpose of PAN.

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### HCE, bit [8]

Hypervisor Call instruction enable. Enables HVC instructions at EL3 and, if EL2 is enabled in the current Security state, at EL2 and EL1, in both Execution states, reported using EC syndrome value `0x00`.

| HCE | Meaning |
| --- | --- |
| 0b0 | HVC instructions are **UNDEFINED**. |
| 0b1 | HVC instructions are enabled at EL3, EL2, and EL1. |

> HVC instructions are always **UNDEFINED** at EL0 and, if Secure EL2 is disabled, at Secure EL1. Any resulting exception is taken from the current Exception level to the current Exception level.

If EL2 is not implemented, this bit is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### SMD, bit [7]

Secure Monitor Call disable. Disables `SMC` instructions at EL1 and above, from any Security state and both Execution states, reported using EC syndrome value `0x00`.

| SMD | Meaning |
| --- | --- |
| 0b0 | `SMC` instructions are enabled at EL3, EL2 and EL1. |
| 0b1 | `SMC` instructions are **UNDEFINED**. |

> `SMC` instructions are always **UNDEFINED** at EL0. Any resulting exception is taken from the current Exception level to the current Exception level.
>
> If [HCR_EL2](AArch64-hcr_el2.md).TSC or [HCR](AArch32-hcr.md).TSC traps attempted EL1 execution of `SMC` instructions to EL2, that trap has priority over this disable.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [6]

Reserved, **RES0**.

#### Bits [5:4]

Reserved, **RES1**.

#### EA, bit [3]

External Abort and SError exception routing.

| EA | Meaning |
| --- | --- |
| 0b0 | When executing at Exception levels below EL3, External aborts and SError exceptions are not taken to EL3.<br>In addition, when executing at EL3:<br>• SError exceptions are not taken.<br>• External aborts are taken to EL3. |
| 0b1 | When executing at any Exception level, External aborts and SError exceptions are taken to EL3. |

This field has no effect on the routing of virtual or delegated SError exceptions.

For more information, see 'Asynchronous exception routing'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### FIQ, bit [2]

Physical FIQ Routing.

| FIQ | Meaning |
| --- | --- |
| 0b0 | When executing at Exception levels below EL3, physical FIQ interrupts are not taken to EL3.<br>When executing at EL3, physical FIQ interrupts are not taken. |
| 0b1 | When executing at any Exception level, physical FIQ interrupts are taken to EL3. |

For more information, see 'Asynchronous exception routing'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### IRQ, bit [1]

Physical IRQ Routing.

| IRQ | Meaning |
| --- | --- |
| 0b0 | When executing at Exception levels below EL3, physical IRQ interrupts are not taken to EL3.<br>When executing at EL3, physical IRQ interrupts are not taken. |
| 0b1 | When executing at any Exception level, physical IRQ interrupts are taken to EL3. |

For more information, see 'Asynchronous exception routing'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### NS, bit [0] when FEAT_RME is implemented

Non-secure bit. This field is used in combination with SCR_EL3.NSE to select the Security state of EL2 and lower Exception levels.

| NSE | NS | Meaning |
| --- | --- | --- |
| `0b0` | `0b0` | Secure. |
| `0b0` | `0b1` | Non-secure. |
| `0b1` | `0b0` | Reserved. |
| `0b1` | `0b1` | Realm. |

When Secure state is not implemented, SCR_EL3.NS is **RES1** and its Effective value is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Non-secure bit.

| NS | Meaning |
| --- | --- |
| 0b0 | Indicates that EL0 and EL1 are in Secure state.<br>When FEAT_SEL2 is implemented and SCR_EL3.EEL2 == 1, then EL2 is using AArch64 and in Secure state. |
| 0b1 | Indicates that Exception levels lower than EL3 are in Non-secure state, so memory accesses from those Exception levels cannot access Secure memory. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SCR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0001, op2 = 0b000)`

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
    X{64}(t) = SCR_EL3();
end;
```

```asm
MSR SCR_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0001, op2 = 0b000)`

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
    SCR_EL3() = X{64}(t);
end;
```
