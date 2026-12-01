# STR (table) — Store ZT0 register

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/str_zt_br.html)

This instruction stores the 64-byte ZT0 register to the memory address provided in the 64-bit scalar base register. This instruction is unpredicated.

The store is performed as contiguous byte accesses, with no endian conversion and no guarantee of single-copy atomicity larger than a byte. However, if alignment is checked, then the base register must be aligned to 16 bytes.

This instruction does not require the PE to be in Streaming SVE mode, and it is expected that this instruction will not experience a significant slowdown due to contention with other PEs that are executing in Streaming SVE mode.

### SME2 class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..22 | 21..16 | 15 | 14..10 | 9..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 11 | 0000 | 100 | 111111 (opc) | 1 | 00000 | Rn | 000 | 00 (opc2) |

#### Encoding

```asm
STR ZT0, [<Xn|SP>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let n : integer = UInt(Rn);
let esize : integer{} = 8;
```

## Assembler Symbols

- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
CheckSMEEnabled();
CheckSMEZT0Enabled();
let tablesize : integer{} = 512;
let elements : integer = tablesize DIV esize;
var addr : bits(64);
let table : bits(tablesize) = ZT0{tablesize}();
let contiguous : boolean = TRUE;
let nontemporal : boolean = FALSE;
let tagchecked : boolean = n != 31;
let accdesc : AccessDescriptor = CreateAccDescSME(MemOp_STORE, nontemporal, contiguous,
                                                  tagchecked);
if n == 31 then
    CheckSPAlignment();
    addr = SP{64}();
else
    addr = X{64}(n);
end;
let aligned : boolean = IsAlignedSize(addr, 16);
if !aligned && AlignmentEnforced() then
    let fault : FaultRecord = AlignmentFault(accdesc, addr);
    AArch64_Abort(fault);
end;
for e = 0 to elements-1 do
    AArch64_MemSingle{esize}(addr, accdesc, aligned) = table[e*:esize];
    addr = AddressIncrement(addr, esize DIV 8, accdesc);
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
