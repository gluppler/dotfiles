# LDTR — Load register (unprivileged)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldtr.html)

This instruction loads a word or doubleword from memory, and writes it to a register. The address that is used for the load is calculated from a base register and an immediate offset.

Explicit Memory effects produced by the instruction behave as if the instruction was executed at EL0 if the *Effective value* of PSTATE.UAO is 0 and either:

- The instruction is executed at EL1.
- The instruction is executed at EL2 when the *Effective value* of *HCR_EL2()*.{E2H, TGE} is '11'.

Otherwise, the Explicit Memory effects operate with the restrictions determined by the Exception level at which the instruction is executed.

For information about addressing modes, see *Load/Store addressing modes*.

| 31..30 | 29..27 | 26 | 25..24 | 23..22 | 21 | 20..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1x (size) | 111 | 0 (VR) | 00 | 01 (opc) | 0 | imm9 | 10 | Rn | Rt |

#### 32-bit encoding (size == 10)

```asm
LDTR <Wt>, [<Xn|SP>{, #<simm>}]
```

#### 64-bit encoding (size == 11)

```asm
LDTR <Xt>, [<Xn|SP>{, #<simm>}]
```

#### Decode (all encodings)

```asl
let scale : integer{} = UInt(size);
let offset : bits(64) = SignExtend{}(imm9);
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<simm>`**: Is the optional signed immediate byte offset, in the range -256 to 255, defaulting to 0 and encoded in the "imm9" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.

## Shared Decode

```asl
let t : integer = UInt(Rt);
let n : integer = UInt(Rn);
let datasize : integer{} = 8 << scale;
let regsize : integer{} = if datasize == 64 then 64 else 32;
let nontemporal : boolean = FALSE;
let tagchecked : boolean = n != 31;
```

## Operation

```asl
var address : bits(64);

let privileged : boolean = AArch64_IsUnprivAccessPriv();
let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_LOAD, nontemporal, privileged,
                                                  tagchecked, t);

if n == 31 then
    CheckSPAlignment();
    address = SP{64}();
else
    address = X{64}(n);
end;

address = AddressAdd(address, offset, accdesc);

let data : bits(datasize) = Mem{datasize}(address, accdesc);
X{regsize}(t) = ZeroExtend{regsize}(data);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
