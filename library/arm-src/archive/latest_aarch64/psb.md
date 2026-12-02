# PSB — Profiling synchronization barrier

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/psb.html)

This instruction is a barrier that ensures that all existing profiling data for the current PE has been formatted, and profiling buffer addresses have been translated such that all writes to the profiling buffer have been initiated. For information about the synchronization behavior when a `DSB` instruction follows a `PSB` instruction in program order, see *Synchronization and Statistical Profiling*.

If *FEAT_SPE* is not implemented, this instruction executes as a `NOP`.

### System class (FEAT_SPE)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0010 (CRm) | 001 (op2) | 11111 |

#### Encoding

```asm
PSB CSYNC
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SPE) then EndOfDecode(Decode_NOP); end;
```

## Operation

```asl
CheckPSBTrap();

ProfilingSynchronizationBarrier();
```
