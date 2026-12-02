# PIR_EL3 — Permission Indirection Register 3 (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pir_el3.html)

Stage 1 Permission Indirection Register for privileged access of the EL3 translation regime.

### Configuration

This register is present only when FEAT_S1PIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PIR_EL3 are **UNDEFINED**.

### Attributes

PIR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | Perm15 |
| `[59:56]` | Perm14 |
| `[55:52]` | Perm13 |
| `[51:48]` | Perm12 |
| `[47:44]` | Perm11 |
| `[43:40]` | Perm10 |
| `[39:36]` | Perm9 |
| `[35:32]` | Perm8 |
| `[31:28]` | Perm7 |
| `[27:24]` | Perm6 |
| `[23:20]` | Perm5 |
| `[19:16]` | Perm4 |
| `[15:12]` | Perm3 |
| `[11:8]` | Perm2 |
| `[7:4]` | Perm1 |
| `[3:0]` | Perm0 |

#### Perm<m>, bits [4m+3:4m], for m = 15 to 0

Represents stage 1 Base Permissions.

| Perm\<m\> | Meaning |
| --- | --- |
| 0b0000 | No access. Overlay applied. |
| 0b0001 | Read. Overlay applied. |
| 0b0010 | Execute. Overlay applied. |
| 0b0011 | Read and Execute. Overlay applied. |
| 0b0100 | Reserved. Treated as No access. Overlay applied. |
| 0b0101 | Read and Write. Overlay applied. |
| 0b0110 | Read, Write, and Execute. Overlay applied. WXN control applied. |
| 0b0111 | Read, Write, and Execute. Overlay applied. |
| 0b1000 | Read. Overlay not applied. |
| 0b1001 | If FEAT_GCS is implemented:<br>Read, GCS Read, and GCS Write. Overlay not applied.<br>Otherwise:<br>Reserved. Treated as No access. Overlay not applied. |
| 0b1010 | Read and Execute. Overlay not applied. |
| 0b1011 | Reserved. Treated as No access. Overlay not applied. |
| 0b1100 | Read and Write. Overlay not applied. |
| 0b1101 | Reserved. Treated as No access. Overlay not applied. |
| 0b1110 | Read, Write, and Execute. Overlay not applied. |
| 0b1111 | Reserved. Treated as No access. Overlay not applied. |

This field is permitted to be cached in a TLB.

When stage 1 Indirect Permission mechanism is disabled, this register is ignored.

Unless otherwise specified, the WXN control is not applied.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PIR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0010, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = PIR_EL3();
end;
```

```asm
MSR PIR_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0010, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().PIR_EL3 == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        PIR_EL3() = X{64}(t);
    end;
end;
```
