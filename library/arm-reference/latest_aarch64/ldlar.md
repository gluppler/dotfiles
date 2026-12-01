# LDLAR — Load LOAcquire register

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldlar.html)

This instruction loads a 32-bit word or 64-bit doubleword from memory, and writes it to a register.

`LDLAR` loads from memory with Acquire semantics.

For more information about memory ordering semantics, see *Load LOAcquire, Store LORelease* and *Load-Acquire, Load-AcquirePC, and Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

### No offset class (FEAT_LOR)

| 31..30 | 29..23 | 22 | 21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 0010001 | 1 (L) | 0 | (1)(1)(1)(1)(1) (Rs) | 0 (o0) | (1)(1)(1)(1)(1) (Rt2) | Rn | Rt |

#### 32-bit encoding (size == 10)

```asm
LDLAR <Wt>, [<Xn|SP>{, #0}]
```

#### 64-bit encoding (size == 11)

```asm
LDLAR <Xt>, [<Xn|SP>{, #0}]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_LOR) then EndOfDecode(Decode_UNDEF); end;

let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);

let datasize : integer{} = 8 << UInt(size);
let regsize : integer{} = if datasize == 64 then 64 else 32;
let acquire : boolean = TRUE;
let tagchecked : boolean = n != 31;
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.

## Operation

```asl
var address : bits(64);

let accdesc : AccessDescriptor = CreateAccDescLOR(MemOp_LOAD, tagchecked, acquire, t);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

let data : bits(datasize) = Mem{datasize}(address, accdesc);
X{regsize}(t) = ZeroExtend{regsize}(data);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
