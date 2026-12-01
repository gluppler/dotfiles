# ERETAA, ERETAB — Exception return, with pointer authentication

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ereta.html)

This instruction authenticates the address in ELR, using SP as the modifier and the specified key, restores *PSTATE* from the SPSR for the current Exception level, and branches to the authenticated address.

Key A is used for `ERETAA`. Key B is used for `ERETAB`.

If the authentication passes, the PE continues execution at the target of the branch. For information on behavior if the authentication fails, see *Faulting on pointer authentication*.

The authenticated address is not written back to ELR.

The SPSR is checked for the current Exception level for an illegal return event. See *Illegal exception returns from AArch64 state*.

`ERETAA` and `ERETAB` are **UNDEFINED** at EL0.

### Integer class (FEAT_PAuth)

| 31..25 | 24..21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1101011 | 0100 (opc) | 11111 (op2) | 0000 | 1 (A) | M | 11111 (Rn) | 11111 (op4) |

#### ERETAA encoding (M == 0)

```asm
ERETAA
```

#### ERETAB encoding (M == 1)

```asm
ERETAB
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;

let use_key_a : boolean = (M == '0');
let pac : boolean = TRUE;
let auth_then_branch : boolean = TRUE;
```

## Operation

```asl
if PSTATE.EL == EL0 then Undefined(); end;
AArch64_CheckForERetTrap(pac, use_key_a);

var target : bits(64) = ELR_ELx();
let modifier : bits(64) = SP{64}();
if use_key_a then
    target = AuthIA(target, modifier, auth_then_branch);
else
    target = AuthIB(target, modifier, auth_then_branch);
end;

AArch64_ExceptionReturn(target, SPSR_ELx());
```
