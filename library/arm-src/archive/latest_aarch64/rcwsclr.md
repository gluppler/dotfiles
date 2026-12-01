# RCWSCLR, RCWSCLRA, RCWSCLRAL, RCWSCLRL — Read check write software atomic bit clear on doubleword in memory

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/rcwsclr.html)

This instruction atomically loads a 64-bit doubleword from memory, performs a bitwise AND with the complement of the value held in a register on it, and conditionally stores the result back to memory. Storing of the result back to memory is conditional on RCW Checks and RCWS Checks. The value initially loaded from memory is returned in the destination register. If the RCW Checks fail or the RCWS Checks fail, the architecture permits writing the value read from the location to memory. If the write is performed, the read and the write occur atomically such that no other modification of the memory location can take place between the read and the write. This instruction updates the condition flags based on the result of the RCW Checks and RCWS Checks.

- If the destination register is not XZR, `RCWSCLRA` and `RCWSCLRAL` load from memory with acquire semantics.
- `RCWSCLRL` and `RCWSCLRAL` store to memory with release semantics.
- `RCWSCLR` has neither acquire nor release semantics.

> #### Note
>
> This instruction is for performing atomic updates of translation table entries and not for general use.

### Integer class (FEAT_THE)

| 31 | 30 | 29..27 | 26 | 25..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 (S) | 111 | 0 (VR) | 00 | A | R | 1 | Rs | 1 (o3) | 001 (opc) | 00 | Rn | Rt |

#### RCWSCLR encoding (A == 0 && R == 0)

```asm
RCWSCLR <Xs>, <Xt>, [<Xn|SP>]
```

#### RCWSCLRA encoding (A == 1 && R == 0)

```asm
RCWSCLRA <Xs>, <Xt>, [<Xn|SP>]
```

#### RCWSCLRAL encoding (A == 1 && R == 1)

```asm
RCWSCLRAL <Xs>, <Xt>, [<Xn|SP>]
```

#### RCWSCLRL encoding (A == 0 && R == 1)

```asm
RCWSCLRL <Xs>, <Xt>, [<Xn|SP>]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_THE) then EndOfDecode(Decode_UNDEF); end;
let s : integer{} = UInt(Rs);
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);
let soft : boolean = TRUE;

let acquire : boolean = A == '1' && t != 31;
let release : boolean = R == '1';
let tagchecked : boolean = n != 31;
```

## Assembler Symbols

- **`<Xs>`**: Is the 64-bit name of the general-purpose register to be stored, encoded in the "Rs" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be loaded, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
if IsD128Enabled(PSTATE.EL) then Undefined(); end;

var address : bits(64);
let newdata : bits(64) = X{}(s);
var readdata : bits(64);
var nzcv : bits(4);

let accdesc : AccessDescriptor = CreateAccDescRCW(MemAtomicOp_BIC, soft, acquire, release,
                                                  tagchecked, t, s);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

let compdata : bits(64) = ARBITRARY : bits(64);    // Irrelevant when not executing CAS
(nzcv, readdata) = MemAtomicRCW{64}(address, compdata, newdata, accdesc);

PSTATE.[N,Z,C,V] = nzcv;
X{64}(t) = readdata;    // Return the old value when t!=31
```
