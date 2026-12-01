# TRCRSCTLR<n>, n = 2 - 31 — Trace Resource Selection Control Register <n>

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcrsctlrn.html)

Controls the selection of the resources in the trace unit.

### Configuration

External register TRCRSCTLR\<n\> bits [31:0] are architecturally mapped to AArch64 System register [TRCRSCTLR\<n\>[31:0]](AArch64-trcrsctlrn.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCRSCTLR\<n\> are **RES0**.

Resource selector 0 always returns FALSE.

Resource selector 1 always returns TRUE.

Resource selectors are implemented in pairs. Each odd numbered resource selector is part of a pair with the even numbered resource selector that is numbered as one less than it. For example, resource selectors 2 and 3 form a pair.

### Attributes

TRCRSCTLR\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:22]` | RES0 |
| `[21]` | PAIRINV |
| `[20]` | INV |
| `[19:16]` | GROUP |
| `[15:0]` | SELECT |

#### Bits [31:22]

Reserved, **RES0**.

#### PAIRINV, bit [21] when n is even

Controls whether the combined result from a resource selector pair is inverted.

| PAIRINV | Meaning |
| --- | --- |
| 0b0 | Do not invert the combined output of the 2 resource selectors. |
| 0b1 | Invert the combined output of the 2 resource selectors. |

If:

- A is the register TRCRSCTLR\<n\>.
- B is the register TRCRSCTLR\<n+1\>.

Then the combined output of the 2 resource selectors A and B depends on the value of (A.PAIRINV, A.INV, B.INV) as follows:

- `0b000` -> A and B.
- `0b001` -> Reserved.
- `0b010` -> not(A) and B.
- `0b011` -> not(A) and not(B).
- `0b100` -> not(A) or not(B).
- `0b101` -> not(A) or B.
- `0b110` -> Reserved.
- `0b111` -> A or B.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### INV, bit [20]

Controls whether the resource, that TRCRSCTLR\<n\>.GROUP and TRCRSCTLR\<n\>.SELECT selects, is inverted.

| INV | Meaning |
| --- | --- |
| 0b0 | Do not invert the output of this selector. |
| 0b1 | Invert the output of this selector. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### GROUP, bits [19:16]

Selects a group of resources.

| GROUP | Meaning | SELECT |
| --- | --- | --- |
| 0b0000 | External Input Selectors. | SELECT encoding for External Input Selectors |
| 0b0001 | PE Comparator Inputs. | SELECT encoding for PE Comparator Inputs |
| 0b0010 | Counters and Sequencer. | SELECT encoding for Counters and Sequencer |
| 0b0011 | Single-shot Comparator Controls. | SELECT encoding for Single-shot Comparator Controls |
| 0b0100 | Single Address Comparators. | SELECT encoding for Single Address Comparators |
| 0b0101 | Address Range Comparators. | SELECT encoding for Address Range Comparators |
| 0b0110 | Context Identifier Comparators. | SELECT encoding for Context Identifier Comparators |
| 0b0111 | Virtual Context Identifier Comparators. | SELECT encoding for Virtual Context Identifier Comparators |

All other values are reserved.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### SELECT, bits [15:0]

Resource Specific Controls. Contains the controls specific to the resource group selected by GROUP, described in the following sections.

### SELECT encoding for External Input Selectors

| Bits | Field |
| --- | --- |
| `[15:4]` | RES0 |
| `[3]` | EXTIN[3] |
| `[2]` | EXTIN[2] |
| `[1]` | EXTIN[1] |
| `[0]` | EXTIN[0] |

#### Bits [15:4]

Reserved, **RES0**.

#### EXTIN[<m>], bit [m], for m = 3 to 0

Selects one or more External Inputs.

| EXTIN[\<m\>] | Meaning |
| --- | --- |
| 0b0 | Ignore EXTIN \<m\>. |
| 0b1 | Select EXTIN \<m\>. |

This bit is **RES0** if m >= [TRCIDR5](ext-trcidr5.md).NUMEXTINSEL.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

### SELECT encoding for PE Comparator Inputs

| Bits | Field |
| --- | --- |
| `[15:8]` | RES0 |
| `[7]` | PECOMP[7] |
| `[6]` | PECOMP[6] |
| `[5]` | PECOMP[5] |
| `[4]` | PECOMP[4] |
| `[3]` | PECOMP[3] |
| `[2]` | PECOMP[2] |
| `[1]` | PECOMP[1] |
| `[0]` | PECOMP[0] |

#### Bits [15:8]

Reserved, **RES0**.

#### PECOMP[<m>], bit [m], for m = 7 to 0

Selects one or more PE Comparator Inputs.

| PECOMP[\<m\>] | Meaning |
| --- | --- |
| 0b0 | Ignore PE Comparator Input \<m\>. |
| 0b1 | Select PE Comparator Input \<m\>. |

This bit is **RES0** if m >= [TRCIDR4](ext-trcidr4.md).NUMPC.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

### SELECT encoding for Counters and Sequencer

| Bits | Field |
| --- | --- |
| `[15:8]` | RES0 |
| `[7]` | SEQUENCER[3] |
| `[6]` | SEQUENCER[2] |
| `[5]` | SEQUENCER[1] |
| `[4]` | SEQUENCER[0] |
| `[3]` | COUNTERS[3] |
| `[2]` | COUNTERS[2] |
| `[1]` | COUNTERS[1] |
| `[0]` | COUNTERS[0] |

#### Bits [15:8]

Reserved, **RES0**.

#### SEQUENCER[<m>], bit [m+4], for m = 3 to 0

Sequencer states.

| SEQUENCER[\<m\>] | Meaning |
| --- | --- |
| 0b0 | Ignore Sequencer state \<m\>. |
| 0b1 | Select Sequencer state \<m\>. |

This bit is **RES0** if m >= [TRCIDR5](ext-trcidr5.md).NUMSEQSTATE.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### COUNTERS[<m>], bit [m], for m = 3 to 0

Counters resources at zero.

| COUNTERS[\<m\>] | Meaning |
| --- | --- |
| 0b0 | Ignore Counter \<m\>. |
| 0b1 | Select Counter \<m\> is zero. |

This bit is **RES0** if m >= [TRCIDR5](ext-trcidr5.md).NUMCNTR.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

### SELECT encoding for Single-shot Comparator Controls

| Bits | Field |
| --- | --- |
| `[15:8]` | RES0 |
| `[7]` | SINGLE_SHOT[7] |
| `[6]` | SINGLE_SHOT[6] |
| `[5]` | SINGLE_SHOT[5] |
| `[4]` | SINGLE_SHOT[4] |
| `[3]` | SINGLE_SHOT[3] |
| `[2]` | SINGLE_SHOT[2] |
| `[1]` | SINGLE_SHOT[1] |
| `[0]` | SINGLE_SHOT[0] |

#### Bits [15:8]

Reserved, **RES0**.

#### SINGLE_SHOT[<m>], bit [m], for m = 7 to 0

Selects one or more Single-shot Comparator Controls.

| SINGLE_SHOT[\<m\>] | Meaning |
| --- | --- |
| 0b0 | Ignore Single-shot Comparator Control \<m\>. |
| 0b1 | Select Single-shot Comparator Control \<m\>. |

This bit is **RES0** if m >= [TRCIDR4](ext-trcidr4.md).NUMSSCC.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

### SELECT encoding for Single Address Comparators

| Bits | Field |
| --- | --- |
| `[15]` | SAC[15] |
| `[14]` | SAC[14] |
| `[13]` | SAC[13] |
| `[12]` | SAC[12] |
| `[11]` | SAC[11] |
| `[10]` | SAC[10] |
| `[9]` | SAC[9] |
| `[8]` | SAC[8] |
| `[7]` | SAC[7] |
| `[6]` | SAC[6] |
| `[5]` | SAC[5] |
| `[4]` | SAC[4] |
| `[3]` | SAC[3] |
| `[2]` | SAC[2] |
| `[1]` | SAC[1] |
| `[0]` | SAC[0] |

#### SAC[<m>], bit [m], for m = 15 to 0

Selects one or more Single Address Comparators.

| SAC[\<m\>] | Meaning |
| --- | --- |
| 0b0 | Ignore Single Address Comparator \<m\>. |
| 0b1 | Select Single Address Comparator \<m\>. |

This bit is **RES0** if m >= 2 × [TRCIDR4](ext-trcidr4.md).NUMACPAIRS.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

### SELECT encoding for Address Range Comparators

| Bits | Field |
| --- | --- |
| `[15:8]` | RES0 |
| `[7]` | ARC[7] |
| `[6]` | ARC[6] |
| `[5]` | ARC[5] |
| `[4]` | ARC[4] |
| `[3]` | ARC[3] |
| `[2]` | ARC[2] |
| `[1]` | ARC[1] |
| `[0]` | ARC[0] |

#### Bits [15:8]

Reserved, **RES0**.

#### ARC[<m>], bit [m], for m = 7 to 0

Selects one or more Address Range Comparators.

| ARC[\<m\>] | Meaning |
| --- | --- |
| 0b0 | Ignore Address Range Comparator \<m\>. |
| 0b1 | Select Address Range Comparator \<m\>. |

This bit is **RES0** if m >= [TRCIDR4](ext-trcidr4.md).NUMACPAIRS.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

### SELECT encoding for Context Identifier Comparators

| Bits | Field |
| --- | --- |
| `[15:8]` | RES0 |
| `[7]` | CID[7] |
| `[6]` | CID[6] |
| `[5]` | CID[5] |
| `[4]` | CID[4] |
| `[3]` | CID[3] |
| `[2]` | CID[2] |
| `[1]` | CID[1] |
| `[0]` | CID[0] |

#### Bits [15:8]

Reserved, **RES0**.

#### CID[<m>], bit [m], for m = 7 to 0

Selects one or more Context Identifier Comparators.

| CID[\<m\>] | Meaning |
| --- | --- |
| 0b0 | Ignore Context Identifier Comparator \<m\>. |
| 0b1 | Select Context Identifier Comparator \<m\>. |

This bit is **RES0** if m >= [TRCIDR4](ext-trcidr4.md).NUMCIDC.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

### SELECT encoding for Virtual Context Identifier Comparators

| Bits | Field |
| --- | --- |
| `[15:8]` | RES0 |
| `[7]` | VMID[7] |
| `[6]` | VMID[6] |
| `[5]` | VMID[5] |
| `[4]` | VMID[4] |
| `[3]` | VMID[3] |
| `[2]` | VMID[2] |
| `[1]` | VMID[1] |
| `[0]` | VMID[0] |

#### Bits [15:8]

Reserved, **RES0**.

#### VMID[<m>], bit [m], for m = 7 to 0

Selects one or more Virtual Context Identifier Comparators.

| VMID[\<m\>] | Meaning |
| --- | --- |
| 0b0 | Ignore Virtual Context Identifier Comparator \<m\>. |
| 0b1 | Select Virtual Context Identifier Comparator \<m\>. |

This bit is **RES0** if m >= [TRCIDR4](ext-trcidr4.md).NUMVMIDC.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRCRSCTLR<n>

Must be programmed if any of the following are true:

- [TRCCNTCTLR\<a\>](ext-trccntctlrn.md).RLDEVENT_TYPE == 0 and [TRCCNTCTLR\<a\>](ext-trccntctlrn.md).RLDEVENT_SEL == n.
- [TRCCNTCTLR\<a\>](ext-trccntctlrn.md).RLDEVENT_TYPE == 1 and [TRCCNTCTLR\<a\>](ext-trccntctlrn.md).RLDEVENT_SEL == n/2.
- [TRCCNTCTLR\<a\>](ext-trccntctlrn.md).CNTEVENT_TYPE == 0 and [TRCCNTCTLR\<a\>](ext-trccntctlrn.md).CNTEVENT_SEL == n.
- [TRCCNTCTLR\<a\>](ext-trccntctlrn.md).CNTEVENT_TYPE == 1 and [TRCCNTCTLR\<a\>](ext-trccntctlrn.md).CNTEVENT_SEL == n/2.
- [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT0_TYPE == 0 and [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT0_SEL == n.
- [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT0_TYPE == 1 and [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT0_SEL == n/2.
- [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT1_TYPE == 0 and [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT1_SEL == n.
- [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT1_TYPE == 1 and [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT1_SEL == n/2.
- [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT2_TYPE == 0 and [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT2_SEL == n.
- [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT2_TYPE == 1 and [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT2_SEL == n/2.
- [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT3_TYPE == 0 and [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT3_SEL == n.
- [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT3_TYPE == 1 and [TRCEVENTCTL0R](ext-trceventctl0r.md).EVENT3_SEL == n/2.
- [TRCSEQEVR\<a\>](ext-trcseqevrn.md).B_TYPE == 0 and [TRCSEQEVR\<a\>](ext-trcseqevrn.md).B_SEL = n.
- [TRCSEQEVR\<a\>](ext-trcseqevrn.md).B_TYPE == 1 and [TRCSEQEVR\<a\>](ext-trcseqevrn.md).B_SEL = n/2.
- [TRCSEQEVR\<a\>](ext-trcseqevrn.md).F_TYPE == 0 and [TRCSEQEVR\<a\>](ext-trcseqevrn.md).F_SEL = n.
- [TRCSEQEVR\<a\>](ext-trcseqevrn.md).F_TYPE == 1 and [TRCSEQEVR\<a\>](ext-trcseqevrn.md).F_SEL = n/2.
- [TRCSEQRSTEVR](ext-trcseqrstevr.md).RST_TYPE == 0 and [TRCSEQRSTEVR](ext-trcseqrstevr.md).RST_SEL == n.
- [TRCSEQRSTEVR](ext-trcseqrstevr.md).RST_TYPE == 1 and [TRCSEQRSTEVR](ext-trcseqrstevr.md).RST_SEL == n/2.
- [TRCTSCTLR](ext-trctsctlr.md).EVENT_TYPE == 0 and [TRCTSCTLR](ext-trctsctlr.md).EVENT_SEL == n.
- [TRCTSCTLR](ext-trctsctlr.md).EVENT_TYPE == 1 and [TRCTSCTLR](ext-trctsctlr.md).EVENT_SEL == n/2.
- [TRCVICTLR](ext-trcvictlr.md).EVENT_TYPE == 0 and [TRCVICTLR](ext-trcvictlr.md).EVENT_SEL == n.
- [TRCVICTLR](ext-trcvictlr.md).EVENT_TYPE == 1 and [TRCVICTLR](ext-trcvictlr.md).EVENT_SEL == n/2.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCRSCTLR<n> can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x200` + (4 * n) | TRCRSCTLR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n >= NUM_TRACE_RESOURCE_SELECTOR_PAIRS * 2, accesses to this register are **RES0**.
- Otherwise, accesses to this register are **RW**.
