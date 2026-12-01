# AUTIASPPC — Authenticate return address using key A, using an immediate offset

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/autiasppc_imm.html)

This instruction authenticates an instruction address, using two modifiers and key A.

If the authentication passes, the upper bits of the address are restored to enable subsequent use of the address. For information on behavior if the authentication fails, see *Faulting on pointer authentication*.

The address is in X30.

The first modifier is in SP.

The second modifier is the address of a program label.

### Integer class (FEAT_PAuth_LR)

| 31 | 30..29 | 28..26 | 25..23 | 22..21 | 20..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 11 | 100 | 111 | 00 (opc) | imm16 | 11111 (Rd) |

#### Encoding

```asm
AUTIASPPC <label>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_PAuth_LR) then EndOfDecode(Decode_UNDEF); end;

let d : integer = 30;
let offset : bits(64) = ZeroExtend{}(imm16::'00');
let auth_combined : boolean = FALSE;
```

## Assembler Symbols

- **`<label>`**: Is the program label whose address is to be calculated. Its negative offset from the address of this instruction, a multiple of 4 in the range -262140 to 0, is encoded as an unsigned value in the "imm16" field as \<label\>/4.

## Operation

```asl
let pac_addr : bits(64) = PC64() - offset;

X{64}(d) = AuthIA2(X{64}(d), SP{64}(), pac_addr, auth_combined);
```
