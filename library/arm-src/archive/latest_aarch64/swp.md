# SWP, SWPA, SWPAL, SWPL — Swap word or doubleword in memory

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/swp.html)

This instruction atomically loads a 32-bit word or 64-bit doubleword from a memory location, and stores the value held in a register back to the same memory location. The value initially loaded from memory is returned in the destination register.

- If the destination register is not one of WZR or XZR, `SWPA` and `SWPAL` load from memory with acquire semantics.
- `SWPL` and `SWPAL` store to memory with release semantics.
- `SWP` has neither acquire nor release semantics.

For more information about memory ordering semantics, see *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 111 | 0 (VR) | 00 | A | R | 1 | Rs | 1 (o3) | 000 (opc) | 00 | Rn | Rt |

#### 32-bit SWP encoding (size == 10 && A == 0 && R == 0)

```asm
SWP <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit SWPA encoding (size == 10 && A == 1 && R == 0)

```asm
SWPA <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit SWPAL encoding (size == 10 && A == 1 && R == 1)

```asm
SWPAL <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit SWPL encoding (size == 10 && A == 0 && R == 1)

```asm
SWPL <Ws>, <Wt>, [<Xn|SP>]
```

#### 64-bit SWP encoding (size == 11 && A == 0 && R == 0)

```asm
SWP <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit SWPA encoding (size == 11 && A == 1 && R == 0)

```asm
SWPA <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit SWPAL encoding (size == 11 && A == 1 && R == 1)

```asm
SWPAL <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit SWPL encoding (size == 11 && A == 0 && R == 1)

```asm
SWPL <Xs>, <Xt>, [<Xn|SP>]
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

- **`<Ws>`**: Is the 32-bit name of the general-purpose register to be stored, encoded in the "Rs" field.
- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be loaded, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Xs>`**: Is the 64-bit name of the general-purpose register to be stored, encoded in the "Rs" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be loaded, encoded in the "Rt" field.

## Operation

```asl
var address : bits(64);
var data : bits(datasize);
var store_value : bits(datasize);

let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_SWP, acquire, release,
                                                       tagchecked, privileged, t, s);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

store_value = X{datasize}(s);

// Irrelevant when not executing CAS
let comparevalue : bits(datasize) = ARBITRARY : bits(datasize);
data = MemAtomic{datasize}(address, comparevalue, store_value, accdesc);

X{regsize}(t) = ZeroExtend{regsize}(data);
```
