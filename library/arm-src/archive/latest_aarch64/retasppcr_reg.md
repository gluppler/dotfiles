# RETAASPPCR, RETABSPPCR — Return from subroutine, with enhanced pointer authentication using a register

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/retasppcr_reg.html)

This instruction authenticates the address that is held in LR, using SP as the first modifier, the value in the specified register as the second modifier, and the specified key, and branches to the authenticated address.

Key A is used for `RETAASPPCR`. Key B is used for `RETABSPPCR`.

If the authentication passes, the PE continues execution at the target of the branch. For information on behavior if the authentication fails, see *Faulting on pointer authentication*.

The authenticated address is not written back to LR.

This instruction provides a hint that this is a subroutine return.

### Integer class (FEAT_PAuth_LR)

| 31..25 | 24..21 | 20..16 | 15..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- |
| 1101011 | 0010 (opc) | 11111 (op2) | 00001 | M | 11111 (Rn) | != 11111 (Rm) |

#### RETAASPPCR encoding (M == 0)

```asm
RETAASPPCR <Xm>
```

#### RETABSPPCR encoding (M == 1)

```asm
RETABSPPCR <Xm>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_PAuth_LR) then EndOfDecode(Decode_UNDEF); end;
let m : integer = UInt(Rm);
let use_key_a : boolean = M == '0';
let auth_then_branch : boolean = TRUE;
```

## Assembler Symbols

- **`<Xm>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rm" field.

## Operation

```asl
var inst_type : GCSInstruction;
var target : bits(64) = X{64}(30);

let modifier : bits(64) = SP{64}();
let modifier2 : bits(64) = X{64}(m);

if use_key_a then
    target = AuthIA2(target, modifier, modifier2, auth_then_branch);
else
    target = AuthIB2(target, modifier, modifier2, auth_then_branch);
end;

if IsFeatureImplemented(FEAT_GCS) && GCSPCREnabled(PSTATE.EL) then
    inst_type = if use_key_a then GCSInstType_PRETAA else GCSInstType_PRETAB;
    target = LoadCheckGCSRecord(target, inst_type);
    SetCurrentGCSPointer(GetCurrentGCSPointer() + 8);
end;

// Value in BTypeNext will be used to set PSTATE.BTYPE
BTypeNext = '00';

let branch_conditional : boolean = FALSE;
BranchTo{64}(target, BranchType_RET, branch_conditional);
```
