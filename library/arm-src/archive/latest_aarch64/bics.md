# BICS (shifted register) — Bitwise bit clear (shifted register), setting flags

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bics.html)

This instruction performs a bitwise AND between a register value and the complement of an optionally-shifted register value, and writes the result to the destination register. It updates the condition flags based on the result.

| 31 | 30..29 | 28..24 | 23..22 | 21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 11 (opc) | 01010 | shift | 1 (N) | Rm | imm6 | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
BICS <Wd>, <Wn>, <Wm>{, <shift> #<amount>}
```

#### 64-bit encoding (sf == 1)

```asm
BICS <Xd>, <Xn>, <Xm>{, <shift> #<amount>}
```

#### Decode (all encodings)

```asl
if sf == '0' && imm6[5] == '1' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let datasize : integer{} = 32 << UInt(sf);
let shift_type : ShiftType = DecodeShift(shift);
let shift_amount : integer = UInt(imm6);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<shift>`**: Is the optional shift to be applied to the final source, defaulting to LSL and encoded in "shift":

  | shift | \<shift\> |
  | --- | --- |
  | 00 | LSL |
  | 01 | LSR |
  | 10 | ASR |
  | 11 | ROR |
- **`<amount>`**: For the "32-bit" variant: is the shift amount, in the range 0 to 31, defaulting to 0 and encoded in the "imm6" field.
- **`<amount>`**: For the "64-bit" variant: is the shift amount, in the range 0 to 63, defaulting to 0 and encoded in the "imm6" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register, encoded in the "Rm" field.

## Operation

```asl
let operand1 : bits(datasize) = X{datasize}(n);
let operand2 : bits(datasize) = ShiftReg{datasize}(m, shift_type, shift_amount);
let result : bits(datasize) = operand1 AND NOT operand2;

X{datasize}(d) = result;
PSTATE.[N,Z,C,V] = result[datasize-1]::IsZeroBit{datasize}(result)::'00';
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
