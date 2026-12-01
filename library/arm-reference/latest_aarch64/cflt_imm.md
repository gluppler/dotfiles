# CFLT<cc> (immediate) — Compare register with immediate and fault

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cflt_imm.html)

This instruction compares the value in a register with an immediate, and generates a Conditional fault exception if the comparison is true. If an exception is generated, the \<reason\> operand is copied to *ESR_ELx*.

This instruction does not affect the condition flags.

This instruction is used by the pseudo-instructions [CFLTGE (immediate)](cfltge_imm.md), [CFLTHS (immediate)](cflths_imm.md), [CFLTLE (immediate)](cfltle_imm.md), [CFLTLS (immediate)](cfltls_imm.md), [CFLTNZ](cfltnz_imm.md), and [CFLTZ](cfltz_imm.md).

### Fault class (FEAT_CFLT)

| 31 | 30..24 | 23..21 | 20..16 | 15..12 | 11..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1110110 | cc | imm9h | 0000 | imm2 | 0 | imm9l | Rt |

#### 32-bit greater than encoding (sf == 0 && cc == 000)

```asm
CFLTGT #<reason>, <Wt>, #<imm>
```

#### 32-bit less than encoding (sf == 0 && cc == 001)

```asm
CFLTLT #<reason>, <Wt>, #<imm>
```

#### 32-bit higher encoding (sf == 0 && cc == 010)

```asm
CFLTHI #<reason>, <Wt>, #<imm>
```

#### 32-bit lower encoding (sf == 0 && cc == 011)

```asm
CFLTLO #<reason>, <Wt>, #<imm>
```

#### 32-bit equal encoding (sf == 0 && cc == 100)

```asm
CFLTEQ #<reason>, <Wt>, #<imm>
```

#### 32-bit not equal encoding (sf == 0 && cc == 101)

```asm
CFLTNE #<reason>, <Wt>, #<imm>
```

#### 64-bit greater than encoding (sf == 1 && cc == 000)

```asm
CFLTGT #<reason>, <Xt>, #<imm>
```

#### 64-bit less than encoding (sf == 1 && cc == 001)

```asm
CFLTLT #<reason>, <Xt>, #<imm>
```

#### 64-bit higher encoding (sf == 1 && cc == 010)

```asm
CFLTHI #<reason>, <Xt>, #<imm>
```

#### 64-bit lower encoding (sf == 1 && cc == 011)

```asm
CFLTLO #<reason>, <Xt>, #<imm>
```

#### 64-bit equal encoding (sf == 1 && cc == 100)

```asm
CFLTEQ #<reason>, <Xt>, #<imm>
```

#### 64-bit not equal encoding (sf == 1 && cc == 101)

```asm
CFLTNE #<reason>, <Xt>, #<imm>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_CFLT) then EndOfDecode(Decode_UNDEF); end;
let datasize : integer{} = 32 << UInt(sf);
let t : integer = UInt(Rt);
let imm : bits(9) = imm9h::imm9l;
let reason : bits(16) = ZeroExtend{}(imm2);

var cmp : CmpOp;
var unsigned : boolean;

case cc of
    when '000' => cmp = Cmp_GT; unsigned = FALSE;
    when '001' => cmp = Cmp_LT; unsigned = FALSE;
    when '010' => cmp = Cmp_GT; unsigned = TRUE;
    when '011' => cmp = Cmp_LT; unsigned = TRUE;
    when '100' => cmp = Cmp_EQ; unsigned = FALSE;
    when '101' => cmp = Cmp_NE; unsigned = FALSE;
    otherwise  => EndOfDecode(Decode_UNDEF);
end;
```

## Assembler Symbols

- **`<reason>`**: Is a 2-bit unsigned immediate, in the range 0 to 3, encoded in the "imm2" field.
- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be tested, encoded in the "Rt" field.
- **`<imm>`**: For the "32-bit equal", "32-bit greater than", "32-bit less than", "32-bit not equal", "64-bit equal", "64-bit greater than", "64-bit less than", and "64-bit not equal" variants: is a signed immediate, in the range -256 to 255, encoded in "imm9h:imm9l".
- **`<imm>`**: For the "32-bit higher", "32-bit lower", "64-bit higher", and "64-bit lower" variants: is an unsigned immediate, in the range 0 to 511, encoded in "imm9h:imm9l".
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be tested, encoded in the "Rt" field.

## Operation

```asl
CheckCFLTEnabled();

let operand1 : bits(datasize) = X{}(t);

var cond : boolean;
let value1 : integer = if unsigned then UInt(operand1) else SInt(operand1);
let value2 : integer = if unsigned then UInt(imm) else SInt(imm);

case cmp of
    when Cmp_EQ => cond = value1 == value2;
    when Cmp_NE => cond = value1 != value2;
    when Cmp_LT => cond = value1 < value2;
    when Cmp_GT => cond = value1 > value2;
end;
if cond then
    let isflt : boolean = FALSE;
    AArch64_ConditionalFault(isflt, reason);
end;
```
