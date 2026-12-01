# LDLARH — Load LOAcquire register halfword

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldlarh.html)

This instruction loads a halfword from memory, zero-extends it, and writes it to a register.

`LDLARH` loads from memory with Acquire semantics.

For more information about memory ordering semantics, see *Load LOAcquire, Store LORelease* and *Load-Acquire, Load-AcquirePC, and Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

### No offset class (FEAT_LOR)

| 31..30 | 29..28 | 27 | 26 | 25 | 24..23 | 22 | 21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 (size) | 00 | 1 | 0 | 0 | 01 | 1 (L) | 0 | (1)(1)(1)(1)(1) (Rs) | 0 (o0) | (1)(1)(1)(1)(1) (Rt2) | Rn | Rt |

#### Encoding

```asm
LDLARH <Wt>, [<Xn|SP>{, #0}]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_LOR) then EndOfDecode(Decode_UNDEF); end;

let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);

let acquire : boolean = TRUE;
let tagchecked : boolean = n != 31;
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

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

let data : bits(16) = Mem{16}(address, accdesc);
X{32}(t) = ZeroExtend{32}(data);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
