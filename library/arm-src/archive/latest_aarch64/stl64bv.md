# STL64BV — Single-copy atomic 64-byte store-release with status result

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stl64bv.html)

This instruction stores eight 64-bit doublewords from consecutive registers to a memory location, and writes the status result of the store to a register. The store starts at register Xt, with the data being formed as Data[511:0] = X(t+7)::X(t+6)::X(t+5)::X(t+4)::X(t+3)::X(t+2)::X(t+1)::Xt. The data is stored atomically and is required to be 64-byte aligned.

It is **IMPLEMENTATION DEFINED** which memory locations support this instruction. A memory location that supports `STL64BV` also supports `ST64BV`, `ST64BV0`, and `STL64BV0`.

`STL64BV` stores to memory with release semantics.

For more information, including about the memory types accessible and how the accesses are performed, see *Single-copy atomic 64-byte load/store*.

### Integer class (FEAT_LS64_V && FEAT_LSC64B)

| 31..30 | 29..28 | 27 | 26 | 25 | 24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11 (size) | 11 | 1 | 0 (VR) | 0 | 0 | 0 (A) | 1 (R) | 1 | Rs | 1 (o3) | 011 (opc) | 00 | Rn | Rt |

#### Encoding

```asm
STL64BV <Xs>, <Xt>, [<Xn|SP>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_LSC64B) then EndOfDecode(Decode_UNDEF); end;
if !IsFeatureImplemented(FEAT_LS64_V) then EndOfDecode(Decode_UNDEF); end;
if Rt[4:3] == '11' || Rt[0] == '1' then EndOfDecode(Decode_UNDEF); end;
let withstatus : boolean = TRUE;
let s : integer{} = UInt(Rs);
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);
let tagchecked : boolean = n != 31;
let acqrel : boolean = TRUE;
```

## Assembler Symbols

- **`<Xs>`**: Is the 64-bit name of the general-purpose register into which the status result of this instruction is written, encoded in the "Rs" field.

  The value returned is:

  - **0xFFFFFFFFFFFFFFFF**: If the memory location accessed does not support this instruction. In this case, the value at the memory location is **UNKNOWN**.
  - **!= 0xFFFFFFFFFFFFFFFF**: If the memory location accessed does support this instruction. In this case, the peripheral that provides the response defines the returned value and provides information on the state of the memory update at the memory location.

  If XZR is used, then the return value is ignored.
- **`<Xt>`**: Is the 64-bit name of the first general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
CheckST64BVEnabled(acqrel);

var data : bits(512);
var address : bits(64);
var value : bits(64);

let accdesc : AccessDescriptor = CreateAccDescLS64(MemOp_STORE, withstatus, acqrel, tagchecked);

for i = 0 to 7 do
    value = X{64}(t+i);
    if BigEndian(accdesc.acctype) then value = BigEndianReverse{64}(value); end;
    data[63+64*i : 64*i] = value;
end;

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

let status : bits(64) = MemStore64BWithRet(address, data, accdesc);

if s != 31 then X{64}(s) = status; end;
```
