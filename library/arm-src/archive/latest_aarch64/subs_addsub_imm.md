# SUBS (immediate) — Subtract immediate value, setting flags

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/subs_addsub_imm.html)

This instruction subtracts an optionally-shifted immediate value from a register value, and writes the result to the destination register. It updates the condition flags based on the result.

This instruction is used by the alias [CMP (immediate)](cmp_subs_addsub_imm.md).

| 31 | 30 | 29 | 28..23 | 22 | 21..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1 (op) | 1 (S) | 100010 | sh | imm12 | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
SUBS <Wd>, <Wn|WSP>, #<imm>{, <shift>}
```

#### 64-bit encoding (sf == 1)

```asm
SUBS <Xd>, <Xn|SP>, #<imm>{, <shift>}
```

#### Decode (all encodings)

```asl
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let datasize : integer{} = 32 << UInt(sf);

let imm : bits(24) = if sh == '0' then Zeros{12}::imm12 else imm12::Zeros{12};
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn|WSP>`**: Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.
- **`<imm>`**: Is an unsigned immediate, in the range 0 to 4095, encoded in the "imm12" field.
- **`<shift>`**: Is the optional left shift to apply to the immediate, defaulting to LSL #0 and encoded in "sh":

  | sh | \<shift\> |
  | --- | --- |
  | 0 | LSL #0 |
  | 1 | LSL #12 |
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn|SP>`**: Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [CMP (immediate)](cmp_subs_addsub_imm.md) | `Rd == '11111'` |

## Operation

```asl
let operand1 : bits(datasize) = if n == 31 then SP{datasize}() else X{datasize}(n);
let operand2 : bits(datasize) = NOT ZeroExtend{datasize}(imm);

var result : bits(datasize);
var nzcv : bits(4);

(result, nzcv) = AddWithCarry{datasize}(operand1, operand2, '1');

X{datasize}(d) = result;
PSTATE.[N,Z,C,V] = nzcv;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
