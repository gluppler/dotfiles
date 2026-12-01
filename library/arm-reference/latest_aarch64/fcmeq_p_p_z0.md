# FCM<cc> (zero) — Floating-point compare with zero

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fcmeq_p_p_z0.html)

This instruction compares Active floating-point elements in the source vector with zero, and places the boolean results of the specified comparison in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction does not set the condition flags.

| \<cc\> | Comparison |
| --- | --- |
| EQ | equal |
| GE | greater than or equal |
| GT | greater than |
| LE | less than or equal |
| LT | less than |
| NE | not equal |
| UO | unordered |

It has encodings from 6 classes: Equal , Greater than , Greater than or equal , Less than , Less than or equal and Not equal

### Equal class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15..13 | 12..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 010 | 0 | 1 (eq) | 0 (lt) | 001 | Pg | Zn | 0 (ne) | Pd |

#### Encoding

```asm
FCMEQ <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Pd);
let op : CmpOp = Cmp_EQ;
```

### Greater than class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15..13 | 12..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 010 | 0 | 0 (eq) | 0 (lt) | 001 | Pg | Zn | 1 (ne) | Pd |

#### Encoding

```asm
FCMGT <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Pd);
let op : CmpOp = Cmp_GT;
```

### Greater than or equal class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15..13 | 12..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 010 | 0 | 0 (eq) | 0 (lt) | 001 | Pg | Zn | 0 (ne) | Pd |

#### Encoding

```asm
FCMGE <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Pd);
let op : CmpOp = Cmp_GE;
```

### Less than class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15..13 | 12..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 010 | 0 | 0 (eq) | 1 (lt) | 001 | Pg | Zn | 0 (ne) | Pd |

#### Encoding

```asm
FCMLT <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Pd);
let op : CmpOp = Cmp_LT;
```

### Less than or equal class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15..13 | 12..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 010 | 0 | 0 (eq) | 1 (lt) | 001 | Pg | Zn | 1 (ne) | Pd |

#### Encoding

```asm
FCMLE <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Pd);
let op : CmpOp = Cmp_LE;
```

### Not equal class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15..13 | 12..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 010 | 0 | 1 (eq) | 1 (lt) | 001 | Pg | Zn | 0 (ne) | Pd |

#### Encoding

```asm
FCMNE <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Pd);
let op : CmpOp = Cmp_NE;
```

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let mask : bits(PL) = P{}(g);
let operand : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
var result : bits(PL);
let psize : integer{} = esize DIV 8;

for e = 0 to elements-1 do
    if ActivePredicateElement{PL}(mask, e, esize) then
        let element : bits(esize) = operand[e*:esize];
        var res : boolean;
        case op of
            when Cmp_EQ => res = FPCompareEQ{esize}(element, 0[esize-1:0], FPCR());
            when Cmp_GE => res = FPCompareGE{esize}(element, 0[esize-1:0], FPCR());
            when Cmp_GT => res = FPCompareGT{esize}(element, 0[esize-1:0], FPCR());
            when Cmp_NE => res = FPCompareNE{esize}(element, 0[esize-1:0], FPCR());
            when Cmp_LT => res = FPCompareGT{esize}(0[esize-1:0], element, FPCR());
            when Cmp_LE => res = FPCompareGE{esize}(0[esize-1:0], element, FPCR());
        end;
        let pbit : bit = if res then '1' else '0';
        result[e*:psize] = ZeroExtend{psize}(pbit);
    else
        result[e*:psize] = ZeroExtend{psize}('0');
    end;
end;

P{PL}(d) = result;
```

## Operational information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the predicate register written by this instruction might be significantly delayed.
