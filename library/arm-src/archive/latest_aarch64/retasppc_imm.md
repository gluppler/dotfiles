# RETAASPPC, RETABSPPC — Return from subroutine, with enhanced pointer authentication using an immediate offset

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/retasppc_imm.html)

This instruction authenticates the address that is held in LR, using SP as the first modifier, the specified immediate subtracted from PC as the second modifier, and the specified key, and branches to the authenticated address.

Key A is used for `RETAASPPC`. Key B is used for `RETABSPPC`.

If the authentication passes, the PE continues execution at the target of the branch. For information on behavior if the authentication fails, see *Faulting on pointer authentication*.

The authenticated address is not written back to LR.

This instruction provides a hint that this is a subroutine return.

### Integer class (FEAT_PAuth_LR)

| 31..24 | 23..21 | 20..5 | 4..0 |
| --- | --- | --- | --- |
| 01010101 | 00x (opc) | imm16 | 11111 (op2) |

#### RETAASPPC encoding (opc == 000)

```asm
RETAASPPC <label>
```

#### RETABSPPC encoding (opc == 001)

```asm
RETABSPPC <label>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_PAuth_LR) then EndOfDecode(Decode_UNDEF); end;

let use_key_a : boolean = opc[0] == '0';
let offset : bits(64) = ZeroExtend{}(imm16::'00');
let auth_then_branch : boolean = TRUE;
```

## Assembler Symbols

- **`<label>`**: Is the program label whose address is to be calculated. Its negative offset from the address of this instruction, a multiple of 4 in the range -262140 to 0, is encoded as an unsigned value in the "imm16" field as \<label\>/4.

## Operation

```asl
var inst_type : GCSInstruction;
var target : bits(64) = X{64}(30);

let modifier : bits(64) = SP{64}();
let modifier2 : bits(64) = PC64() - offset;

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
