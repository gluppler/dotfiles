# x86-64 Essentials

x86-64 provides 16 general-purpose 64-bit registers (`rax`–`r15`) plus `rip` and `rflags`.

## Register Widths

| 64-bit | 32-bit (zero-extends) | 16-bit | 8-bit low | Role (System V) |
| --- | --- | --- | --- | --- |
| `rax` | `eax` | `ax` | `al` | Return value, syscall number |
| `rdi` | `edi` | `di` | `dil` | 1st argument |
| `rsi` | `esi` | `si` | `sil` | 2nd argument |
| `rdx` | `edx` | `dx` | `dl` | 3rd argument, 2nd return |
| `rcx` | `ecx` | `cx` | `cl` | 4th argument, shift count |
| `r8`–`r9` | `r8d`–`r9d` | `r8w`–`r9w` | `r8b`–`r9b` | 5th and 6th arguments |
| `rsp`, `rbp` | `esp`, `ebp` | `sp`, `bp` | `spl`, `bpl` | Stack and frame pointers |

## Linux x86-64 Syscall ABI

Place the syscall number in `rax`, arguments in `rdi`, `rsi`, `rdx`, `r10`, `r8`, `r9`, and execute `syscall`. The kernel clobbers `rcx` and `r11`.
