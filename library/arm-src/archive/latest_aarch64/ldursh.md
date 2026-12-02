# LDURSH — Load register signed halfword (unscaled)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldursh.html)

This instruction calculates an address from a base register and an immediate offset, loads a signed halfword from memory, sign-extends it, and writes it to a register. For information about addressing modes, see *Load/Store addressing modes*.

| 31..30 | 29..27 | 26 | 25..24 | 23..22 | 21 | 20..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 (size) | 111 | 0 (VR) | 00 | 1x (opc) | 0 | imm9 | 00 | Rn | Rt |

#### 32-bit encoding (opc == 11)

```asm
LDURSH <Wt>, [<Xn|SP>{, #<simm>}]
```

#### 64-bit encoding (opc == 10)

```asm
LDURSH <Xt>, [<Xn|SP>{, #<simm>}]
```

#### Decode (all encodings)

```asl
let offset : bits(64) = SignExtend{}(imm9);
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<simm>`**: Is the optional signed immediate byte offset, in the range -256 to 255, defaulting to 0 and encoded in the "imm9" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.

## Shared Decode

```asl
let n : integer = UInt(Rn);
let t : integer = UInt(Rt);
let datasize : integer{} = 16;
let regsize : integer{} = 64 >> UInt(opc[0]);
let nontemporal : boolean = FALSE;
let tagchecked : boolean = n != 31;
```

## Operation

```asl
var address : bits(64);

let privileged : boolean = PSTATE.EL != EL0;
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
X{regsize}(t) = SignExtend{regsize}(data);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
