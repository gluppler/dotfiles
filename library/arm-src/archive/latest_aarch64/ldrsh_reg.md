# LDRSH (register) — Load register signed halfword (register)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ldrsh_reg.html)

This instruction calculates an address from a base register value and an offset register value, loads a halfword from memory, sign-extends it, and writes it to a register. For information about addressing modes, see *Load/Store addressing modes*.

| 31..30 | 29..27 | 26 | 25..24 | 23..22 | 21 | 20..16 | 15..13 | 12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 (size) | 111 | 0 (VR) | 00 | 1x (opc) | 1 | Rm | option | S | 10 | Rn | Rt |

#### 32-bit encoding (opc == 11)

```asm
LDRSH <Wt>, [<Xn|SP>, (<Wm>|<Xm>){, <extend> {<amount>}}]
```

#### 64-bit encoding (opc == 10)

```asm
LDRSH <Xt>, [<Xn|SP>, (<Wm>|<Xm>){, <extend> {<amount>}}]
```

#### Decode (all encodings)

```asl
if option[1] == '0' then EndOfDecode(Decode_UNDEF); end;         // sub-word index
let extend_type : ExtendType = DecodeRegExtend(option);
let shift : integer{} = if S == '1' then 1 else 0;
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.
- **`<Wm>`**: When option\<0\> is set to 0, is the 32-bit name of the general-purpose index register, encoded in the "Rm" field.
- **`<Xm>`**: When option\<0\> is set to 1, is the 64-bit name of the general-purpose index register, encoded in the "Rm" field.
- **`<extend>`**: Is the index extend/shift specifier, defaulting to LSL, and which must be omitted for the LSL option when \<amount\> is omitted, encoded in "option":

  | option | \<extend\> |
  | --- | --- |
  | 010 | UXTW |
  | 011 | LSL |
  | 110 | SXTW |
  | 111 | SXTX |
- **`<amount>`**: Is the index shift amount, optional only when \<extend\> is not LSL. Where it is permitted to be optional, it defaults to #0. It is encoded in "S":

  | S | \<amount\> |
  | --- | --- |
  | 0 | #0 |
  | 1 | #1 |
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be transferred, encoded in the "Rt" field.

## Shared Decode

```asl
let t : integer{} = UInt(Rt);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let regsize : integer{} = 64 >> UInt(opc[0]);
let nontemporal : boolean = FALSE;
let tagchecked : boolean = TRUE;
```

## Operation

```asl
let offset : bits(64) = ExtendReg{}(m, extend_type, shift);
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

let data : bits(16) = Mem{16}(address, accdesc);
X{regsize}(t) = SignExtend{regsize}(data);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
