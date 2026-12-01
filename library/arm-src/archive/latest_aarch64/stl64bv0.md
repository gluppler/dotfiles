# STL64BV0 — Single-copy atomic 64-byte EL0 store-release with status result

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stl64bv0.html)

This instruction stores eight 64-bit doublewords from consecutive registers to a memory location, with the bottom 32 bits taken from ACCDATA_EL1, and writes the status result of the store to a register. The store starts at register Xt, with the data being formed as Data[511:0] = X(t+7)::X(t+6)::X(t+5)::X(t+4)::X(t+3)::X(t+2)::X(t+1)::Xt[63:32]::ACCDATA_EL1()[31:0]. The data is stored atomically and is required to be 64-byte aligned.

It is **IMPLEMENTATION DEFINED** which memory locations support this instruction. A memory location that supports `STL64BV0` also supports `ST64BV`, `ST64BV0`, and `STL64BV`.

`STL64BV0` stores to memory with release semantics.

For more information, including about the memory types accessible and how the accesses are performed, see *Single-copy atomic 64-byte load/store*.

### Integer class (FEAT_LS64_ACCDATA && FEAT_LSC64B)

| 31..30 | 29..28 | 27 | 26 | 25 | 24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11 (size) | 11 | 1 | 0 (VR) | 0 | 0 | 0 (A) | 1 (R) | 1 | Rs | 1 (o3) | 010 (opc) | 00 | Rn | Rt |

#### Encoding

```asm
STL64BV0 <Xs>, <Xt>, [<Xn|SP>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_LSC64B) then EndOfDecode(Decode_UNDEF); end;
if !IsFeatureImplemented(FEAT_LS64_ACCDATA) then EndOfDecode(Decode_UNDEF); end;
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
CheckST64BV0Enabled(acqrel);

var data : bits(512);
var address : bits(64);
var value : bits(64);

let accdesc : AccessDescriptor = CreateAccDescLS64(MemOp_STORE, withstatus, acqrel, tagchecked);

let Xt : bits(64) = X{}(t);
value[31:0] = ACCDATA_EL1()[31:0];
value[63:32] = Xt[63:32];
if BigEndian(accdesc.acctype) then value = BigEndianReverse{64}(value); end;
data[63:0] = value;

for i = 1 to 7 do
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
