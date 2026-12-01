# AUTIBSPPCR — Authenticate return address using key B, using a register

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/autibsppcr.html)

This instruction authenticates an instruction address, using two modifiers and key B.

If the authentication passes, the upper bits of the address are restored to enable subsequent use of the address. For information on behavior if the authentication fails, see *Faulting on pointer authentication*.

The address is in X30.

The first modifier is in SP.

The second modifier is in the general-purpose register that is specified by \<Xn\>.

### Integer class (FEAT_PAuth_LR)

| 31 | 30 | 29 | 28 | 27..25 | 24..21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 1 | 0 (S) | 1 | 101 | 0110 | 00001 (opcode2) | 100101 (opcode) | Rn | 11110 (Rd) |

#### Encoding

```asm
AUTIBSPPCR <Xn>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_PAuth_LR) then EndOfDecode(Decode_UNDEF); end;

let d : integer = 30;
let n : integer = UInt(Rn);
let auth_combined : boolean = FALSE;
```

## Assembler Symbols

- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

## Operation

```asl
X{64}(d) = AuthIB2(X{64}(d), SP{64}(), X{64}(n), auth_combined);
```
