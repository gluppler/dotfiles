# SWPT, SWPTA, SWPTAL, SWPTL — Swap unprivileged

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/swpt.html)

This instruction atomically loads a 32-bit word or 64-bit doubleword from a memory location, and stores the value held in a register back to the same memory location. The value initially loaded from memory is returned in the destination register.

- If the destination register is not one of WZR or XZR, `SWPTA` and `SWPTAL` load from memory with acquire semantics.
- `SWPTL` and `SWPTAL` store to memory with release semantics.
- `SWPT` has neither acquire nor release semantics.

For more information about memory ordering semantics, see *Load-Acquire, Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

Explicit Memory effects produced by the instruction behave as if the instruction was executed at EL0 if the *Effective value* of PSTATE.UAO is 0 and either:

- The instruction is executed at EL1.
- The instruction is executed at EL2 when the *Effective value* of *HCR_EL2()*.{E2H, TGE} is '11'.

Otherwise, the Explicit Memory effects operate with the restrictions determined by the Exception level at which the instruction is executed.

### Integer class (FEAT_LSUI)

| 31 | 30 | 29..24 | 23 | 22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | sz | 011001 | A | R | 1 | Rs | 1 (o3) | 000 (opc) | 01 | Rn | Rt |

#### 32-bit SWPT encoding (sz == 0 && A == 0 && R == 0)

```asm
SWPT <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit SWPTA encoding (sz == 0 && A == 1 && R == 0)

```asm
SWPTA <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit SWPTAL encoding (sz == 0 && A == 1 && R == 1)

```asm
SWPTAL <Ws>, <Wt>, [<Xn|SP>]
```

#### 32-bit SWPTL encoding (sz == 0 && A == 0 && R == 1)

```asm
SWPTL <Ws>, <Wt>, [<Xn|SP>]
```

#### 64-bit SWPT encoding (sz == 1 && A == 0 && R == 0)

```asm
SWPT <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit SWPTA encoding (sz == 1 && A == 1 && R == 0)

```asm
SWPTA <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit SWPTAL encoding (sz == 1 && A == 1 && R == 1)

```asm
SWPTAL <Xs>, <Xt>, [<Xn|SP>]
```

#### 64-bit SWPTL encoding (sz == 1 && A == 0 && R == 1)

```asm
SWPTL <Xs>, <Xt>, [<Xn|SP>]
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

let privileged : boolean = AArch64_IsUnprivAccessPriv();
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
