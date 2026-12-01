# HISTCNT — Count matching elements in vector

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/histcnt_z_p_zz.html)

This instruction compares each Active 32 or 64-bit element of the first source vector with all Active elements with an element number less than or equal to its own in the second source vector, and places the count of matching elements in the corresponding element of the destination vector. Inactive elements in the destination vector are set to zero.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

### SVE2 class (FEAT_SVE2)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | size | 1 | Zm | 110 | Pg | Zn | Zd |

#### Encoding

```asm
HISTCNT <Zd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2) then EndOfDecode(Decode_UNDEF); end;
if size IN {'0x'} then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let d : integer = UInt(Zd);
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "size[0]":

  | size[0] | \<T\> |
  | --- | --- |
  | 0 | S |
  | 1 | D |
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.

## Operation

```asl
CheckNonStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let mask : bits(PL) = P{}(g);
let operand1 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
let operand2 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(m) else Zeros{VL};
var result : bits(VL);

for e = 0 to elements-1 do
    var count : integer = 0;
    if ActivePredicateElement{PL}(mask, e, esize) then
        let element1 : bits(esize) = operand1[e*:esize];
        for i = 0 to e do
            if ActivePredicateElement{PL}(mask, i, esize) then
                let element2 : bits(esize) = operand2[i*:esize];
                if element1 == element2 then
                    count = count + 1;
                end;
            end;
        end;
    end;
    result[e*:esize] = count[esize-1:0];
end;

Z{VL}(d) = result;
```
