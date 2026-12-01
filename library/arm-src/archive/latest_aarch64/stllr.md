# STLLR — Store LORelease register

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/stllr.html)

This instruction stores a 32-bit word or a 64-bit doubleword to a memory location, from a register. The instruction also has memory ordering semantics as described in *Load LOAcquire, Store LORelease*. For information about addressing modes, see *Load/Store addressing modes*.

### No offset class (FEAT_LOR)

| 31..30 | 29..23 | 22 | 21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 0010001 | 0 (L) | 0 | (1)(1)(1)(1)(1) (Rs) | 0 (o0) | (1)(1)(1)(1)(1) (Rt2) | Rn | Rt |

#### 32-bit encoding (size == 10)

```asm
STLLR <Wt>, [<Xn|SP>{, #0}]
```

#### 64-bit encoding (size == 11)

```asm
STLLR <Xt>, [<Xn|SP>{, #0}]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_LOR) then EndOfDecode(Decode_UNDEF); end;

let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);

let datasize : integer{} = 8 << UInt(size);
let acquire : boolean = FALSE;
let tagchecked : boolean = n != 31;
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.

## Operation

```asl
var address : bits(64);

let accdesc : AccessDescriptor = CreateAccDescLOR(MemOp_STORE, tagchecked, acquire, t);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

Mem{datasize}(address, accdesc) = X{datasize}(t);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
