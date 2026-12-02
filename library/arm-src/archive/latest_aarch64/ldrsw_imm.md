# LDRSW (immediate) — Load register signed word (immediate)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldrsw_imm.html)

This instruction loads a word from memory, sign-extends it to 64 bits, and writes the result to a register. The address that is used for the load is calculated from a base register and an immediate offset. For information about addressing modes, see *Load/Store addressing modes*.

It has encodings from 3 classes: Post-index , Pre-index and Unsigned offset

### Post-index class

| 31..30 | 29..28 | 27 | 26 | 25 | 24 | 23..22 | 21 | 20..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10 (size) | 11 | 1 | 0 (VR) | 0 | 0 | 10 (opc) | 0 | imm9 | 01 | Rn | Rt |

#### Encoding

```asm
LDRSW <Xt>, [<Xn|SP>], #<simm>
```

#### Decode

```asl
var wback : boolean = TRUE;
let postindex : boolean = TRUE;
let offset : bits(64) = SignExtend{}(imm9);
```

### Pre-index class

| 31..30 | 29..28 | 27 | 26 | 25 | 24 | 23..22 | 21 | 20..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10 (size) | 11 | 1 | 0 (VR) | 0 | 0 | 10 (opc) | 0 | imm9 | 11 | Rn | Rt |

#### Encoding

```asm
LDRSW <Xt>, [<Xn|SP>, #<simm>]!
```

#### Decode

```asl
var wback : boolean = TRUE;
let postindex : boolean = FALSE;
let offset : bits(64) = SignExtend{}(imm9);
```

### Unsigned offset class

| 31..30 | 29..28 | 27 | 26 | 25 | 24 | 23..22 | 21..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10 (size) | 11 | 1 | 0 (VR) | 0 | 1 | 10 (opc) | imm12 | Rn | Rt |

#### Encoding

```asm
LDRSW <Xt>, [<Xn|SP>{, #<pimm>}]
```

#### Decode

```asl
var wback : boolean = FALSE;
let postindex : boolean = FALSE;
let offset : bits(64) = LSL(ZeroExtend{64}(imm12), 2);
```

For information about the **CONSTRAINED UNPREDICTABLE** behavior of this instruction, see *Architectural Constraints on UNPREDICTABLE behaviors*, and particularly *LDRSW (immediate)*.

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<simm>`**: Is the signed immediate byte offset, in the range -256 to 255, encoded in the "imm9" field.
- **`<pimm>`**: Is the optional positive immediate byte offset, a multiple of 4 in the range 0 to 16380, defaulting to 0 and encoded in the "imm12" field as \<pimm\>/4.

## Shared Decode

```asl
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);
let nontemporal : boolean = FALSE;
let tagchecked : boolean = wback || n != 31;

var c : Constraint;
var wb_unknown : boolean = FALSE;
if wback && n == t && n != 31 then
    c = ConstrainUnpredictable(Unpredictable_WBOVERLAPLD);
    assert c IN {Constraint_WBSUPPRESS, Constraint_UNKNOWN, Constraint_UNDEF, Constraint_NOP};
    case c of
        when Constraint_WBSUPPRESS => wback = FALSE;       // Writeback is suppressed
        when Constraint_UNKNOWN =>    wb_unknown = TRUE;   // Writeback is UNKNOWN
        when Constraint_UNDEF =>      EndOfDecode(Decode_UNDEF);
        when Constraint_NOP =>        EndOfDecode(Decode_NOP);
    end;
end;
```

## Operation

```asl
var address : bits(64);

let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_LOAD, nontemporal, privileged,
                                                  tagchecked, t);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

if !postindex then
    address = AddressAdd(address, offset, accdesc);
end;

let data : bits(32) = Mem{32}(address, accdesc);
X{64}(t) = SignExtend{64}(data);

if wback then
    if wb_unknown then
        address = ARBITRARY : bits(64);
    elsif postindex then
        address = AddressAdd(address, offset, accdesc);
    end;
    if n == 31 then
        SP{64}() = address;
    else
        X{64}(n) = address;
    end;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
