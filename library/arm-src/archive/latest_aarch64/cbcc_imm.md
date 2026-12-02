# CB<cc> (immediate) — Compare register with immediate and branch

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cbcc_imm.html)

This instruction compares the value in a register with an immediate, and conditionally branches to a label at a PC-relative offset if the comparison is true. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

This instruction is used by the pseudo-instructions [CBGE (immediate)](cbge_imm.md), [CBHS (immediate)](cbhs_imm.md), [CBLE (immediate)](cble_imm.md), and [CBLS (immediate)](cbls_imm.md).

### Branch class (FEAT_CMPBR)

| 31 | 30..24 | 23..21 | 20..15 | 14 | 13..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- |
| sf | 1110101 | cc | imm6 | 0 | imm9 | Rt |

#### 32-bit greater than encoding (sf == 0 && cc == 000)

```asm
CBGT <Wt>, #<imm>, <label>
```

#### 32-bit less than encoding (sf == 0 && cc == 001)

```asm
CBLT <Wt>, #<imm>, <label>
```

#### 32-bit higher encoding (sf == 0 && cc == 010)

```asm
CBHI <Wt>, #<imm>, <label>
```

#### 32-bit lower encoding (sf == 0 && cc == 011)

```asm
CBLO <Wt>, #<imm>, <label>
```

#### 32-bit equal encoding (sf == 0 && cc == 110)

```asm
CBEQ <Wt>, #<imm>, <label>
```

#### 32-bit not equal encoding (sf == 0 && cc == 111)

```asm
CBNE <Wt>, #<imm>, <label>
```

#### 64-bit greater than encoding (sf == 1 && cc == 000)

```asm
CBGT <Xt>, #<imm>, <label>
```

#### 64-bit less than encoding (sf == 1 && cc == 001)

```asm
CBLT <Xt>, #<imm>, <label>
```

#### 64-bit higher encoding (sf == 1 && cc == 010)

```asm
CBHI <Xt>, #<imm>, <label>
```

#### 64-bit lower encoding (sf == 1 && cc == 011)

```asm
CBLO <Xt>, #<imm>, <label>
```

#### 64-bit equal encoding (sf == 1 && cc == 110)

```asm
CBEQ <Xt>, #<imm>, <label>
```

#### 64-bit not equal encoding (sf == 1 && cc == 111)

```asm
CBNE <Xt>, #<imm>, <label>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_CMPBR) then EndOfDecode(Decode_UNDEF); end;
let datasize : integer{} = 32 << UInt(sf);
let t : integer = UInt(Rt);
let offset : bits(64) = SignExtend{}(imm9::'00');
var op : CmpOp;
var unsigned : boolean;

case cc of
    when '000' => op = Cmp_GT; unsigned = FALSE;
    when '001' => op = Cmp_LT; unsigned = FALSE;
    when '010' => op = Cmp_GT; unsigned = TRUE;
    when '011' => op = Cmp_LT; unsigned = TRUE;
    when '110' => op = Cmp_EQ; unsigned = TRUE;
    when '111' => op = Cmp_NE; unsigned = TRUE;
    otherwise => EndOfDecode(Decode_UNDEF);
end;
let value2 : integer = UInt(imm6);
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be tested, encoded in the "Rt" field.
- **`<imm>`**: Is an unsigned immediate, in the range 0 to 63, encoded in the "imm6" field.
- **`<label>`**: Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range -1024 to 1020, is encoded as "imm9" times 4.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be tested, encoded in the "Rt" field.

## Operation

```asl
let operand1 : bits(datasize) = X{datasize}(t);
let branch_conditional : boolean = TRUE;

let value1 : integer = if unsigned then UInt(operand1) else SInt(operand1);
var cond : boolean;
case op of
    when Cmp_EQ => cond = value1 == value2;
    when Cmp_NE => cond = value1 != value2;
    when Cmp_LT => cond = value1 <  value2;
    when Cmp_GT => cond = value1 >  value2;
end;

if cond then
    BranchTo{64}(PC64() + offset, BranchType_DIR, branch_conditional);
else
    BranchNotTaken(BranchType_DIR, branch_conditional);
end;
```
