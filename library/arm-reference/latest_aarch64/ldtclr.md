# LDTCLR, LDTCLRA, LDTCLRAL, LDTCLRL — Atomic bit clear unprivileged

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldtclr.html)

This instruction atomically loads a 32-bit word or 64-bit doubleword from memory, performs a bitwise AND with the complement of the value held in a register on it, and stores the result back to memory. The value initially loaded from memory is returned in the destination register.

- If the destination register is not one of WZR, or XZR, `LDTCLRA` and `LDTCLRAL` load from memory with acquire semantics.
- `LDTCLRL` and `LDTCLRAL` store to memory with release semantics.
- `LDTCLR` has neither acquire nor release semantics.

For more information about memory ordering semantics, see *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

Explicit Memory effects produced by the instruction behave as if the instruction was executed at EL0 if the *Effective value* of PSTATE.UAO is 0 and either:

- The instruction is executed at EL1.
- The instruction is executed at EL2 when the *Effective value* of *HCR_EL2()*.{E2H, TGE} is '11'.

Otherwise, the Explicit Memory effects operate with the restrictions determined by the Exception level at which the instruction is executed.

This instruction is used by the alias [STTCLR, STTCLRL](sttclr_ldtclr.md).

### Integer class (FEAT_LSUI)

| 31 | 30 | 29..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | sz | 011001 | A | R | 1 | Rs | 0 (o3) | 001 (opc) | 01 | Rn | Rt |

#### 32-bit no memory ordering encoding (sz == 0 && A == 0 && R == 0)

```asm
LDTCLR <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit acquire encoding (sz == 0 && A == 1 && R == 0)

```asm
LDTCLRA <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit acquire-release encoding (sz == 0 && A == 1 && R == 1)

```asm
LDTCLRAL <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit release encoding (sz == 0 && A == 0 && R == 1)

```asm
LDTCLRL <Ws>, <Wt>, [<Xn|SP>]
```

#### 64-bit no memory ordering encoding (sz == 1 && A == 0 && R == 0)

```asm
LDTCLR <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit acquire encoding (sz == 1 && A == 1 && R == 0)

```asm
LDTCLRA <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit acquire-release encoding (sz == 1 && A == 1 && R == 1)

```asm
LDTCLRAL <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit release encoding (sz == 1 && A == 0 && R == 1)

```asm
LDTCLRL <Xs>, <Xt>, [<Xn|SP>]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_LSUI) then EndOfDecode(Decode_UNDEF); end;
let s : integer{} = UInt(Rs);
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);

let datasize : integer{} = 32 << UInt(sz);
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
| [STTCLR, STTCLRL](sttclr_ldtclr.md) | `A == '0' && Rt == '11111'` |

## Operation

```asl
var address : bits(64);

let privileged : boolean = AArch64_IsUnprivAccessPriv();
let accdesc : AccessDescriptor = CreateAccDescAtomicOp(MemAtomicOp_BIC, acquire, release,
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
