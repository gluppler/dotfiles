# systemd Sandboxing & Kernel Hardening

Audit service exposure scores and kernel debugging settings:

```sh
systemd-analyze security
sysctl kernel.yama.ptrace_scope
```

Check `yama` ptrace scope when `gdb` or `pwndbg` attaches to running processes. Test any sysctl hardening against GDB, virtualization, and hardware probes before enabling it globally.
