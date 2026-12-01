# CNTNSAR — Counter-timer Non-secure Access Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cntnsar.html)

Provides the highest-level control of whether frames CNTBaseN and CNTEL0BaseN are accessible by Non-secure accesses.

### Configuration

It is **IMPLEMENTATION DEFINED** whether CNTNSAR is implemented in the Core power domain or in the Debug power domain.

For more information, see 'Power and reset domains for the system level implementation of the Generic Timer'.

### Attributes

CNTNSAR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7]` | NS7 |
| `[6]` | NS6 |
| `[5]` | NS5 |
| `[4]` | NS4 |
| `[3]` | NS3 |
| `[2]` | NS2 |
| `[1]` | NS1 |
| `[0]` | NS0 |

#### Bits [31:8]

Reserved, **RES0**.

#### NS<n>, bit [n], for n = 7 to 0

Non-secure access to frame n.

| NS\<n\> | Meaning |
| --- | --- |
| 0b0 | Secure access only. Behaves as **RES0** to Non-secure accesses.<br>If FEAT_RME is implemented, it is **IMPLEMENTATION DEFINED** whether Root accesses to the specified registers are permitted or behave as **RES0**. For Realm accesses, the specified registers behave as **RES0**. |
| 0b1 | Secure and Non-secure accesses permitted.<br>If FEAT_RME is implemented, it is **IMPLEMENTATION DEFINED** whether Root and Realm accesses to the specified registers are permitted. If not permitted, the specified registers behave as **RES0** for Root and Realm accesses. |

This bit also determines whether, in the CNTCTLBase frame, [CNTACR\<n\>](ext-cntacrn.md) and [CNTVOFF\<n\>](ext-cntvoffn.md) are accessible to Non-secure accesses.

If frame CNTBase\<n\>:

- Is not implemented, then NS\<n\> is **RES0**.
- Is not Configurable access, and is accessible only by Secure accesses, then NS\<n\> is **RES0**.
- Is not Configurable access, and is accessible by both Secure and Non-secure accesses, then NS\<n\> is **RES1**.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing CNTNSAR

In a system that supports the Realm Management Extension, this register is accessible as follows:

- For Root accesses, it is **IMPLEMENTATION DEFINED** whether accesses to the register are permitted or behave as **RES0**.
- For Realm accesses, this register behaves as **RES0**.

In a system that recognizes two Security states, this register is only accessible by Secure accesses.

#### CNTNSAR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| Timer | CNTCTLBase | `0x004` | CNTNSAR |

Accesses to this register are **RW**.
