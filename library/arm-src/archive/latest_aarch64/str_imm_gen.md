# STR (immediate) — Store register (immediate)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/str_imm_gen.html)

This instruction stores a word or a doubleword from a register to memory. The address that is used for the store is calculated from a base register and an immediate offset. For information about addressing modes, see *Load/Store addressing modes*.

It has encodings from 3 classes: Post-index , Pre-index and Unsigned offset

### Post-index class

| 31..30 | 29..27 | 26 | 25..24 | 23..22 | 21 | 20..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 111 | 0 (VR) | 00 | 00 (opc) | 0 | imm9 | 01 | Rn | Rt |

#### 32-bit encoding (size == 10)

```asm
STR <Wt>, [<Xn|SP>], #<simm>
```

#### 64-bit encoding (size == 11)

```asm
STR <Xt>, [<Xn|SP>], #<simm>
```

#### Decode (all encodings)

```asl
let wback : boolean = TRUE;
let postindex : boolean = TRUE;
let scale : integer{} = UInt(size);
let offset : bits(64) = SignExtend{}(imm9);
```

### Pre-index class

| 31..30 | 29..27 | 26 | 25..24 | 23..22 | 21 | 20..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 111 | 0 (VR) | 00 | 00 (opc) | 0 | imm9 | 11 | Rn | Rt |

#### 32-bit encoding (size == 10)

```asm
STR <Wt>, [<Xn|SP>, #<simm>]!
```

#### 64-bit encoding (size == 11)

```asm
STR <Xt>, [<Xn|SP>, #<simm>]!
```

#### Decode (all encodings)

```asl
let wback : boolean = TRUE;
let postindex : boolean = FALSE;
let scale : integer{} = UInt(size);
let offset : bits(64) = SignExtend{}(imm9);
```

### Unsigned offset class

| 31..30 | 29..27 | 26 | 25..24 | 23..22 | 21..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 111 | 0 (VR) | 01 | 00 (opc) | imm12 | Rn | Rt |

#### 32-bit encoding (size == 10)

```asm
STR <Wt>, [<Xn|SP>{, #<pimm>}]
```

#### 64-bit encoding (size == 11)

```asm
STR <Xt>, [<Xn|SP>{, #<pimm>}]
```

#### Decode (all encodings)

```asl
let wback : boolean = FALSE;
let postindex : boolean = FALSE;
let scale : integer{} = UInt(size);
let offset : bits(64) = LSL(ZeroExtend{64}(imm12), scale);
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<simm>`**: Is the signed immediate byte offset, in the range -256 to 255, encoded in the "imm9" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.
- **`<pimm>`**: For the "32-bit" variant: is the optional positive immediate byte offset, a multiple of 4 in the range 0 to 16380, defaulting to 0 and encoded in the "imm12" field as \<pimm\>/4.
- **`<pimm>`**: For the "64-bit" variant: is the optional positive immediate byte offset, a multiple of 8 in the range 0 to 32760, defaulting to 0 and encoded in the "imm12" field as \<pimm\>/8.

## Shared Decode

```asl
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);
let datasize : integer{} = 8 << scale;
let nontemporal : boolean = FALSE;
let tagchecked : boolean = wback || n != 31;

var c : Constraint;
var rt_unknown : boolean = FALSE;
if wback && n == t && n != 31 then
    c = ConstrainUnpredictable(Unpredictable_WBOVERLAPST);
    assert c IN {Constraint_NONE, Constraint_UNKNOWN, Constraint_UNDEF, Constraint_NOP};
    case c of
        when Constraint_NONE =>    rt_unknown = FALSE;    // Value stored is original value
        when Constraint_UNKNOWN => rt_unknown = TRUE;     // Value stored is UNKNOWN
        when Constraint_UNDEF =>   EndOfDecode(Decode_UNDEF);
        when Constraint_NOP =>     EndOfDecode(Decode_NOP);
    end;
end;
```

## Operation

```asl
var address : bits(64);

let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_STORE, nontemporal, privileged,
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

var data : bits(datasize);
if rt_unknown then
    data = ARBITRARY : bits(datasize);
else
    data = X{datasize}(t);
end;

Mem{datasize}(address, accdesc) = data;

if wback then
    if postindex then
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
