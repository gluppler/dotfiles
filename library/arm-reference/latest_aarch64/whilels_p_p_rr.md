# WHILELS (predicate) — While incrementing unsigned scalar lower than or same as scalar

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/whilels_p_p_rr.html)

This instruction generates a predicate that starting from the lowest numbered element is true while the incrementing value of the first, unsigned scalar operand is lower than or the same as the second scalar operand and false thereafter up to the highest numbered element.

If the second scalar operand is equal to the maximum unsigned integer value, then a condition that includes an equality test can never fail and the result will be an all-true predicate.

The full width of the scalar operands is significant for the purposes of comparison, and the full width first operand is incremented by one for each destination predicate element, irrespective of the predicate result element size. The first general-purpose source register is not itself updated.

The predicate result is placed in the predicate destination register. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..14 | 13 | 12 | 11 | 10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | size | 1 | Rm | 00 | 0 | sf | 1 (U) | 1 (lt) | Rn | 1 (eq) | Pd |

#### Encoding

```asm
WHILELS <Pd>.<T>, <R><n>, <R><m>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let rsize : integer{} = 32 << UInt(sf);
let n : integer = UInt(Rn);
let m : integer = UInt(Rm);
let d : integer = UInt(Pd);
let unsigned : boolean = TRUE;
let op : CmpOp = Cmp_LE;
```

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<R>`**: Is a width specifier, encoded in "sf":

  | sf | \<R\> |
  | --- | --- |
  | 0 | W |
  | 1 | X |
- **`<n>`**: Is the number [0-30] of the source general-purpose register or the name ZR (31), encoded in the "Rn" field.
- **`<m>`**: Is the number [0-30] of the source general-purpose register or the name ZR (31), encoded in the "Rm" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let mask : bits(PL) = Ones{};
var operand1 : bits(rsize) = X{}(n);
let operand2 : bits(rsize) = X{}(m);
var result : bits(PL);
var last : boolean = TRUE;
let psize : integer{} = esize DIV 8;

let element2 : integer = if unsigned then UInt(operand2) else SInt(operand2);
for e = 0 to elements-1 do
    let element1 : integer = if unsigned then UInt(operand1) else SInt(operand1);
    var cond : boolean;
    case op of
        when Cmp_LT => cond = (element1 <  element2);
        when Cmp_LE => cond = (element1 <= element2);
    end;

    last = last && cond;
    let pbit : bit = if last then '1' else '0';
    result[e*:psize] = ZeroExtend{psize}(pbit);
    operand1 = operand1 + 1;
end;

PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, esize);
P{PL}(d) = result;
```
