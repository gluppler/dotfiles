# LDAXR — Load-acquire exclusive register

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldaxr.html)

This instruction derives an address from a base register value, loads a 32-bit word or 64-bit doubleword from memory, and writes it to a register. The memory access is atomic. The PE marks the physical address being accessed as an exclusive access. This exclusive access mark is checked by Store Exclusive instructions. See *Synchronization and semaphores*.

`LDAXR` loads from memory with Acquire semantics.

For more information about memory ordering semantics, see *Load-Acquire, Load-AcquirePC, and Store-Release*.

For information about addressing modes, see *Load/Store addressing modes*.

| 31..30 | 29..23 | 22 | 21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 0010000 | 1 (L) | 0 | (1)(1)(1)(1)(1) (Rs) | 1 (o0) | (1)(1)(1)(1)(1) (Rt2) | Rn | Rt |

#### 32-bit encoding (size == 10)

```asm
LDAXR <Wt>, [<Xn|SP>{, #0}]
```

#### 64-bit encoding (size == 11)

```asm
LDAXR <Xt>, [<Xn|SP>{, #0}]
```

#### Decode (all encodings)

```asl
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);

let elsize : integer{} = 8 << UInt(size);
let regsize : integer{} = if elsize == 64 then 64 else 32;
let acqrel : boolean = TRUE;
let tagchecked : boolean = n != 31;
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.

## Operation

```asl
var address : bits(64);
var data : bits(elsize);

let dbytes : integer{} = elsize DIV 8;
let privileged : boolean = PSTATE.EL != EL0;
let accdesc : AccessDescriptor = CreateAccDescExLDST(MemOp_LOAD, acqrel, tagchecked,
                                                     privileged, t);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

AArch64_SetExclusiveMonitors(address, dbytes, accdesc);

data = Mem{elsize}(address, accdesc);
X{regsize}(t) = ZeroExtend{regsize}(data);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
