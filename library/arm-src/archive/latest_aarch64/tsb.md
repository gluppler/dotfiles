# TSB — Trace synchronization barrier

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/tsb.html)

This instruction is a barrier that synchronizes the trace operations of instructions, see *Trace Synchronization Barrier (TSB)*. For information about the synchronization behavior when a `DSB` instruction follows a `TSB` instruction in program order, see:

- *Trace synchronization and memory barriers*.
- *Synchronization in self-hosted trace*.

If *FEAT_TRF* is not implemented, this instruction executes as a `NOP`.

### System class (FEAT_TRF)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0010 (CRm) | 010 (op2) | 11111 |

#### Encoding

```asm
TSB CSYNC
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_TRF) then EndOfDecode(Decode_NOP); end;
```

## Operation

```asl
CheckTSBTrap();

TraceSynchronizationBarrier();
```
