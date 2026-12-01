# CB<cc> (register) — Compare registers and branch

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cbcc_regs.html)

This instruction compares the values in two registers, and conditionally branches to a label at a PC-relative offset if the condition is true. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

This instruction is used by the pseudo-instructions [CBLE (register)](cble_regs.md), [CBLO (register)](cblo_regs.md), [CBLS (register)](cbls_regs.md), and [CBLT (register)](cblt_regs.md).

### Branch class (FEAT_CMPBR)

| 31 | 30..24 | 23..21 | 20..16 | 15..14 | 13..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- |
| sf | 1110100 | cc | Rm | 00 | imm9 | Rt |

#### 32-bit greater than encoding (sf == 0 && cc == 000)

```asm
CBGT <Wt>, <Wm>, <label>
```

#### 32-bit greater than or equal encoding (sf == 0 && cc == 001)

```asm
CBGE <Wt>, <Wm>, <label>
```

#### 32-bit higher encoding (sf == 0 && cc == 010)

```asm
CBHI <Wt>, <Wm>, <label>
```

#### 32-bit higher or same encoding (sf == 0 && cc == 011)

```asm
CBHS <Wt>, <Wm>, <label>
```

#### 32-bit equal encoding (sf == 0 && cc == 110)

```asm
CBEQ <Wt>, <Wm>, <label>
```

#### 32-bit not equal encoding (sf == 0 && cc == 111)

```asm
CBNE <Wt>, <Wm>, <label>
```

#### 64-bit greater than encoding (sf == 1 && cc == 000)

```asm
CBGT <Xt>, <Xm>, <label>
```

#### 64-bit greater than or equal encoding (sf == 1 && cc == 001)

```asm
CBGE <Xt>, <Xm>, <label>
```

#### 64-bit higher encoding (sf == 1 && cc == 010)

```asm
CBHI <Xt>, <Xm>, <label>
```

#### 64-bit higher or same encoding (sf == 1 && cc == 011)

```asm
CBHS <Xt>, <Xm>, <label>
```

#### 64-bit equal encoding (sf == 1 && cc == 110)

```asm
CBEQ <Xt>, <Xm>, <label>
```

#### 64-bit not equal encoding (sf == 1 && cc == 111)

```asm
CBNE <Xt>, <Xm>, <label>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_CMPBR) then EndOfDecode(Decode_UNDEF); end;
let datasize : integer{} = 32 << UInt(sf);
let t : integer = UInt(Rt);
let m : integer = UInt(Rm);
let offset : bits(64) = SignExtend{}(imm9::'00');
var op : CmpOp;
var unsigned : boolean;

case cc of
    when '000' => op = Cmp_GT; unsigned = FALSE;
    when '001' => op = Cmp_GE; unsigned = FALSE;
    when '010' => op = Cmp_GT; unsigned = TRUE;
    when '011' => op = Cmp_GE; unsigned = TRUE;
    when '110' => op = Cmp_EQ; unsigned = TRUE;
    when '111' => op = Cmp_NE; unsigned = TRUE;
    otherwise => EndOfDecode(Decode_UNDEF);
end;
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be tested, encoded in the "Rt" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<label>`**: Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range -1024 to 1020, is encoded as "imm9" times 4.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be tested, encoded in the "Rt" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register, encoded in the "Rm" field.

## Operation

```asl
let operand1 : bits(datasize) = X{datasize}(t);
let operand2 : bits(datasize) = X{datasize}(m);
let branch_conditional : boolean = TRUE;

let value1 : integer = if unsigned then UInt(operand1) else SInt(operand1);
let value2 : integer = if unsigned then UInt(operand2) else SInt(operand2);
var cond : boolean;
case op of
    when Cmp_EQ => cond = value1 == value2;
    when Cmp_NE => cond = value1 != value2;
    when Cmp_GE => cond = value1 >= value2;
    when Cmp_GT => cond = value1 >  value2;
end;

if cond then
    BranchTo{64}(PC64() + offset, BranchType_DIR, branch_conditional);
else
    BranchNotTaken(BranchType_DIR, branch_conditional);
end;
```
