# LDFMINNM, LDFMINNMA, LDFMINNMAL, LDFMINNML — Atomic floating-point minimum number

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldfminnm.html)

This instruction atomically loads a 16-bit, 32-bit, or 64-bit value from memory, calculates the floating-point minimum number with the value held in a register, and stores the result back to memory. The value initially loaded from memory is returned in the destination register.

- `LDFMINNMA` and `LDFMINNMAL` load from memory with acquire semantics.
- `LDFMINNML` and `LDFMINNMAL` store to memory with release semantics.
- `LDFMINNM` has neither acquire nor release semantics.

This instruction:

- Disables alternative floating-point behaviors, as if FPCR.AH is 0.
- Generates only the default NaN, as if FPCR.DN is 1.
- Does not modify the cumulative FPSR exception bits (IDC, IXC, UFC, OFC, DZC, and IOC).
- Disables trapped floating-point exceptions, as if the FPCR trap enable bits (IDE, IXE, UFE, OFE, DZE, and IOE) are all zero.

For more information about memory ordering semantics, see *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

### Floating-point class (FEAT_LSFE)

| 31..30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| size | 111 | 1 (VR) | 00 | A | R | 1 | Rs | 0 (o3) | 111 (opc) | 00 | Rn | Rt |

#### Half-precision no memory ordering encoding (size == 01 && A == 0 && R == 0)

```asm
LDFMINNM <Hs>, <Ht>, [<Xn|SP>]
```

#### Half-precision acquire encoding (size == 01 && A == 1 && R == 0)

```asm
LDFMINNMA <Hs>, <Ht>, [<Xn|SP>]
```

#### Half-precision acquire-release encoding (size == 01 && A == 1 && R == 1)

```asm
LDFMINNMAL <Hs>, <Ht>, [<Xn|SP>]
```

#### Half-precision release encoding (size == 01 && A == 0 && R == 1)

```asm
LDFMINNML <Hs>, <Ht>, [<Xn|SP>]
```

#### Single-precision no memory ordering encoding (size == 10 && A == 0 && R == 0)

```asm
LDFMINNM <Ss>, <St>, [<Xn|SP>]
```

#### Single-precision acquire encoding (size == 10 && A == 1 && R == 0)

```asm
LDFMINNMA <Ss>, <St>, [<Xn|SP>]
```

#### Single-precision acquire-release encoding (size == 10 && A == 1 && R == 1)

```asm
LDFMINNMAL <Ss>, <St>, [<Xn|SP>]
```

#### Single-precision release encoding (size == 10 && A == 0 && R == 1)

```asm
LDFMINNML <Ss>, <St>, [<Xn|SP>]
```

#### Double-precision no memory ordering encoding (size == 11 && A == 0 && R == 0)

```asm
LDFMINNM <Ds>, <Dt>, [<Xn|SP>]
```

#### Double-precision acquire encoding (size == 11 && A == 1 && R == 0)

```asm
LDFMINNMA <Ds>, <Dt>, [<Xn|SP>]
```

#### Double-precision acquire-release encoding (size == 11 && A == 1 && R == 1)

```asm
LDFMINNMAL <Ds>, <Dt>, [<Xn|SP>]
```

#### Double-precision release encoding (size == 11 && A == 0 && R == 1)

```asm
LDFMINNML <Ds>, <Dt>, [<Xn|SP>]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_LSFE) then EndOfDecode(Decode_UNDEF); end;

let t : integer = UInt(Rt);
let n : integer = UInt(Rn);
let s : integer = UInt(Rs);

let datasize : integer{} = 8 << UInt(size);
let acquire : boolean = A == '1';
let release : boolean = R == '1';
let tagchecked : boolean = n != 31;
```

## Assembler Symbols

- **`<Hs>`**: Is the 16-bit name of the SIMD&FP register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Ht>`**: Is the 16-bit name of the SIMD&FP register to be loaded, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Ss>`**: Is the 32-bit name of the SIMD&FP register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<St>`**: Is the 32-bit name of the SIMD&FP register to be loaded, encoded in the "Rt" field.
- **`<Ds>`**: Is the 64-bit name of the SIMD&FP register holding the data value to be operated on with the contents of the memory location, encoded in the "Rs" field.
- **`<Dt>`**: Is the 64-bit name of the SIMD&FP register to be loaded, encoded in the "Rt" field.

## Operation

```asl
AArch64_CheckFPEnabled();
var address : bits(64);
var value : bits(datasize);
var data : bits(datasize);
let accdesc : AccessDescriptor = CreateAccDescFPAtomicOp(MemAtomicOp_FPMINNM, acquire,
                                                         release, tagchecked);

value = V{datasize}(s);
if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

// Irrelevant when not executing CAS
let comparevalue : bits(datasize) = ARBITRARY : bits(datasize);
data = MemAtomic{datasize}(address, comparevalue, value, accdesc);

V{datasize}(t) = data;
```
