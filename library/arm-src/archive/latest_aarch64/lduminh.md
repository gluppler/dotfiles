# LDUMINH, LDUMINAH, LDUMINALH, LDUMINLH — Atomic unsigned minimum on halfword

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/lduminh.html)

This instruction atomically loads a 16-bit halfword from memory, compares it against the value held in a register, and stores the smaller value back to memory, treating the values as unsigned numbers. The value initially loaded from memory is returned in the destination register.

- If the destination register is not WZR, `LDUMINAH` and `LDUMINALH` load from memory with acquire semantics.
- `LDUMINLH` and `LDUMINALH` store to memory with release semantics.
- `LDUMINH` has neither acquire nor release semantics.

For more information about memory ordering semantics, see *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

This instruction is used by the alias [STUMINH, STUMINLH](stuminh_lduminh.md).

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 (size) | 111 | 0 (VR) | 00 | A | R | 1 | Rs | 0 (o3) | 111 (opc) | 00 | Rn | Rt |

#### No memory ordering encoding (A == 0 && R == 0)

```asm
LDUMINH <Ws>, <Wt>, [<Xn|SP>]
```

#### Acquire encoding (A == 1 && R == 0)

```asm
LDUMINAH <Ws>, <Wt>, [<Xn|SP>]
```

#### Acquire-release encoding (A == 1 && R == 1)

```asm
LDUMINALH <Ws>, <Wt>, [<Xn|SP>]
```

#### Release encoding (A == 0 && R == 1)

```asm
LDUMINLH <Ws>, <Wt>, [<Xn|SP>]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_LSE) then EndOfDecode(Decode_UNDEF); end;
let s : integer{} = UInt(Rs);
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);

let acquire : boolean = A == '1' && Rt != '11111';
let release : boolean = R == '1';
let tagchecked : boolean = n != 31;
```

## Assembler Symbols

- **`<Ws>`**: Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be loaded, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [STUMINH, STUMINLH](stuminh_lduminh.md) | `A == '0' && Rt == '11111'` |

## Operation

```asl
var address : bits(64);

let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_UMIN, acquire, release,
                                                       tagchecked, privileged, t, s);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

let comparevalue : bits(16) = ARBITRARY : bits(16); // Irrelevant when not executing CAS
let value : bits(16) = X{16}(s);
let data : bits(16) = MemAtomic{}(address, comparevalue, value, accdesc);

if t != 31 then
    X{32}(t) = ZeroExtend{32}(data);
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
