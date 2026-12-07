# LUKS2 Disk Encryption

Never disable security protections solely to reduce memory or improve benchmark scores.

## Inspect Header & Keyslots

::figure luks2-kdf

Inspect LUKS2 header, keyslots, Argon2id parameters, and cipher configuration without modifying the block device:

```sh
sudo cryptsetup luksDump /dev/<luks-part>
lsblk -o NAME,TYPE,FSTYPE,MOUNTPOINT,SIZE
```

Keep recovery passphrases and LUKS header backups (`cryptsetup luksHeaderBackup`) offline and never commit keys to Git or `/nix/store`.
