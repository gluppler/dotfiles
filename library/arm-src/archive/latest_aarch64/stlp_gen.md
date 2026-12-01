# STLP — Store-release pair of registers

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stlp_gen.html)

This instruction calculates an address from a base register value, and stores two 64-bit doublewords to the calculated address, from two registers. Explicit Memory effects produced by this instruction have Release semantics. For information about memory ordering semantics, see *Load-Acquire, Load-AcquirePC, and Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

### No offset class (FEAT_LSCP)

| 31..30 | 29..28 | 27 | 26 | 25 | 24..23 | 22 | 21 | 20..16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11 (size) | 01 | 1 | 0 | 0 | 10 | 0 (L) | 0 | Rt2 | 0101 (opc2) | 10 | Rn | Rt |

#### Encoding

```asm
STLP <Xt1>, <Xt2>, [<Xn|SP>{, #0}]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_LSCP) then EndOfDecode(Decode_UNDEF); end;

let t : integer{} = UInt(Rt);
let t2 : integer{} = UInt(Rt2);
let n : integer{} = UInt(Rn);
let acquire : boolean = FALSE;
let tagchecked : boolean = n != 31;
let ispair : boolean = TRUE;
```

## Assembler Symbols

- **`<Xt1>`**: Is the 64-bit name of the first general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xt2>`**: Is the 64-bit name of the second general-purpose register to be transferred, encoded in the "Rt2" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
var address : bits(64);
var data1 : bits(64);
var data2 : bits(64);
let accdesc : AccessDescriptor = CreateAccDescAcqRel(MemOp_STORE, tagchecked, ispair,
                                                     acquire, t, t2);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

data1 = X{64}(t);
data2 = X{64}(t2);
let full_data : bits(128) = (if BigEndian(accdesc.acctype) then data1::data2
                                                              else data2::data1);
Mem{128}(address, accdesc) = full_data;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
