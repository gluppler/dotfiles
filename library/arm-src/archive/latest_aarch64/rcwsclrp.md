# RCWSCLRP, RCWSCLRPA, RCWSCLRPAL, RCWSCLRPL — Read check write software atomic bit clear on quadword in memory

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/rcwsclrp.html)

This instruction atomically loads a 128-bit quadword from memory, performs a bitwise AND with the complement of the value held in a pair of registers on it, and conditionally stores the result back to memory. Storing of the result back to memory is conditional on RCW Checks and RCWS Checks. The value initially loaded from memory is returned in the same pair of registers. If the RCW Checks fail or the RCWS Checks fail, the architecture permits writing the value read from the location to memory. If the write is performed, the read and the write occur atomically such that no other modification of the memory location can take place between the read and the write. This instruction updates the condition flags based on the result of the RCW Checks and RCWS Checks.

- `RCWSCLRPA` and `RCWSCLRPAL` load from memory with acquire semantics.
- `RCWSCLRPL` and `RCWSCLRPAL` store to memory with release semantics.
- `RCWSCLRP` has neither acquire nor release semantics.

> #### Note
>
> This instruction is for performing atomic updates of translation table entries and not for general use.

### Integer class (FEAT_D128 && FEAT_THE)

| 31 | 30 | 29..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 (S) | 011001 | A | R | 1 | Rt2 | 1 (o3) | 001 (opc) | 00 | Rn | Rt |

#### RCWSCLRP encoding (A == 0 && R == 0)

```asm
RCWSCLRP <Xt1>, <Xt2>, [<Xn|SP>]
```

#### RCWSCLRPA encoding (A == 1 && R == 0)

```asm
RCWSCLRPA <Xt1>, <Xt2>, [<Xn|SP>]
```

#### RCWSCLRPAL encoding (A == 1 && R == 1)

```asm
RCWSCLRPAL <Xt1>, <Xt2>, [<Xn|SP>]
```

#### RCWSCLRPL encoding (A == 0 && R == 1)

```asm
RCWSCLRPL <Xt1>, <Xt2>, [<Xn|SP>]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_D128) || !IsFeatureImplemented(FEAT_THE) then
    EndOfDecode(Decode_UNDEF);
end;
if Rt  == '11111' then EndOfDecode(Decode_UNDEF); end;
if Rt2 == '11111' then EndOfDecode(Decode_UNDEF); end;
let t : integer{} = UInt(Rt);
let t2 : integer{} = UInt(Rt2);
let n : integer{} = UInt(Rn);
let soft : boolean = TRUE;

let acquire : boolean = A == '1';
let release : boolean = R == '1';
let tagchecked : boolean = n != 31;

var rt_unknown : boolean = FALSE;

if t == t2 then
    let c : Constraint = ConstrainUnpredictable(Unpredictable_LSE128OVERLAP);
    assert c IN {Constraint_UNKNOWN, Constraint_UNDEF, Constraint_NOP};
    case c of
        when Constraint_UNKNOWN => rt_unknown = TRUE;    // result is UNKNOWN
        when Constraint_UNDEF =>   EndOfDecode(Decode_UNDEF);
        when Constraint_NOP =>     EndOfDecode(Decode_NOP);
    end;
end;
```

For information about the **CONSTRAINED UNPREDICTABLE** behavior of this instruction, see *Architectural Constraints on UNPREDICTABLE behaviors*, and particularly *128-bit Atomic Memory Operations*.

## Assembler Symbols

- **`<Xt1>`**: Is the 64-bit name of the first general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xt2>`**: Is the 64-bit name of the second general-purpose register to be transferred, encoded in the "Rt2" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
if !IsD128Enabled(PSTATE.EL) then Undefined(); end;
var address : bits(64);
var value1 : bits(64);
var value2 : bits(64);
var newdata : bits(128);
var readdata : bits(128);
var nzcv : bits(4);

let accdesc : AccessDescriptor = CreateAccDescRCW(MemAtomicOp_BIC, soft, acquire, release,
                                                  tagchecked, t, t2, t, t2);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

value1 = X{64}(t);
value2 = X{64}(t2);

newdata = if BigEndian(accdesc.acctype) then value1::value2 else value2::value1;

let compdata : bits(128) = ARBITRARY : bits(128);    // Irrelevant when not executing CAS
(nzcv, readdata) = MemAtomicRCW{128}(address, compdata, newdata, accdesc);

PSTATE.[N,Z,C,V] = nzcv;
if rt_unknown then
    readdata = ARBITRARY : bits(128);
end;

if BigEndian(accdesc.acctype) then
    X{64}(t) = readdata[127:64];
    X{64}(t2) = readdata[63:0];
else
    X{64}(t) = readdata[63:0];
    X{64}(t2) = readdata[127:64];
end;
```
