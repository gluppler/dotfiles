# SWPH, SWPAH, SWPALH, SWPLH — Swap halfword in memory

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/swph.html)

This instruction atomically loads a 16-bit halfword from a memory location, and stores the value held in a register back to the same memory location. The value initially loaded from memory is returned in the destination register.

- If the destination register is not WZR, `SWPAH` and `SWPALH` load from memory with acquire semantics.
- `SWPLH` and `SWPALH` store to memory with release semantics.
- `SWPH` has neither acquire nor release semantics.

For more information about memory ordering semantics, see *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

### Integer class (FEAT_LSE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 (size) | 111 | 0 (VR) | 00 | A | R | 1 | Rs | 1 (o3) | 000 (opc) | 00 | Rn | Rt |

#### SWPH encoding (A == 0 && R == 0)

```asm
SWPH <Ws>, <Wt>, [<Xn|SP>]
```

#### SWPAH encoding (A == 1 && R == 0)

```asm
SWPAH <Ws>, <Wt>, [<Xn|SP>]
```

#### SWPALH encoding (A == 1 && R == 1)

```asm
SWPALH <Ws>, <Wt>, [<Xn|SP>]
```

#### SWPLH encoding (A == 0 && R == 1)

```asm
SWPLH <Ws>, <Wt>, [<Xn|SP>]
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

- **`<Ws>`**: Is the 32-bit name of the general-purpose register to be stored, encoded in the "Rs" field.
- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be loaded, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
var address : bits(64);
var data : bits(16);
var store_value : bits(16);

let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_SWP, acquire, release,
                                                       tagchecked, privileged, t, s);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

store_value = X{16}(s);

// Irrelevant when not executing CAS
let comparevalue : bits(16) = ARBITRARY : bits(16);
data = MemAtomic{16}(address, comparevalue, store_value, accdesc);

X{32}(t) = ZeroExtend{32}(data);
```
