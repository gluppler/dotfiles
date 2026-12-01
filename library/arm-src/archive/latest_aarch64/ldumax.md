# LDUMAX, LDUMAXA, LDUMAXAL, LDUMAXL — Atomic unsigned maximum on word or doubleword

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldumax.html)

This instruction atomically loads a 32-bit word or 64-bit doubleword from memory, compares it against the value held in a register, and stores the larger value back to memory, treating the values as unsigned numbers. The value initially loaded from memory is returned in the destination register.

- If the destination register is not one of WZR or XZR, `LDUMAXA` and `LDUMAXAL` load from memory with acquire semantics.
- `LDUMAXL` and `LDUMAXAL` store to memory with release semantics.
- `LDUMAX` has neither acquire nor release semantics.

For more information about memory ordering semantics, see *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

This instruction is used by the alias [STUMAX, STUMAXL](stumax_ldumax.md).

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 111 | 0 (VR) | 00 | A | R | 1 | Rs | 0 (o3) | 110 (opc) | 00 | Rn | Rt |

#### 32-bit no memory ordering encoding (size == 10 && A == 0 && R == 0)

```asm
LDUMAX <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit acquire encoding (size == 10 && A == 1 && R == 0)

```asm
LDUMAXA <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit acquire-release encoding (size == 10 && A == 1 && R == 1)

```asm
LDUMAXAL <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit release encoding (size == 10 && A == 0 && R == 1)

```asm
LDUMAXL <Ws>, <Wt>, [<Xn|SP>]
```

#### 64-bit no memory ordering encoding (size == 11 && A == 0 && R == 0)

```asm
LDUMAX <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit acquire encoding (size == 11 && A == 1 && R == 0)

```asm
LDUMAXA <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit acquire-release encoding (size == 11 && A == 1 && R == 1)

```asm
LDUMAXAL <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit release encoding (size == 11 && A == 0 && R == 1)

```asm
LDUMAXL <Xs>, <Xt>, [<Xn|SP>]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_LSE) then EndOfDecode(Decode_UNDEF); end;
let s : integer{} = UInt(Rs);
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);

let datasize : integer{} = 8 << UInt(size);
let regsize : integer{} = if datasize == 64 then 64 else 32;

let acquire : boolean = A == '1' && Rt != '11111';
let release : boolean = R == '1';
let tagchecked : boolean = n != 31;
```

## Assembler Symbols

- **`<Ws>`**: Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be loaded, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Xs>`**: Is the 64-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be loaded, encoded in the "Rt" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [STUMAX, STUMAXL](stumax_ldumax.md) | `A == '0' && Rt == '11111'` |

## Operation

```asl
var address : bits(64);

let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_UMAX, acquire, release,
                                                       tagchecked, privileged, t, s);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

let comparevalue : bits(datasize) = ARBITRARY : bits(datasize); // Irrelevant when not executing CAS
let value : bits(datasize) = X{datasize}(s);
let data : bits(datasize) = MemAtomic{}(address, comparevalue, value, accdesc);

if t != 31 then
    X{regsize}(t) = ZeroExtend{regsize}(data);
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
