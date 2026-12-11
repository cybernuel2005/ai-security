# OverTheWire Bandit: Levels 11 to 15 Writeup

> **Domain:** Linux Command Line, Character Translation, ROT13 Ciphers, Hexdumps, Recursive Compressed Archives, and SSH Identity Keys  
> **Author:** Emmanuel | Secure AI Engineering Learning Path  

---

## Overview

Continuing the OverTheWire Bandit wargame journey, Levels 11 through 15 expand our Unix command-line mastery into character-level stream manipulation (`tr`), decryption ciphers (ROT13), hexadecimal reconstruction (`xxd`), file signature inspection (`file`), recursive compressed archives (`gzip`, `bzip2`, `tar`), and asymmetric SSH authentication using private keys.

---

## Level 11 → Level 12

### Objective
The password for the next level is stored in the file `data.txt`, where all lowercase and uppercase letters have been rotated by 13 positions (ROT13 cipher).

### Commands Used
```bash
cat data.txt | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

### Key Learnings
- **Character Translation (`tr`):** A stream-editing utility that performs character-by-character substitution on standard input.
- **ROT13 Substitution Cipher:** A classic Caesar cipher rotating alphabet characters by 13 positions. Because 13 + 13 = 26, applying the same translation twice reverses the cipher, making encryption and decryption identical.
- **Set Mapping:** Using explicit character ranges (`'A-Za-z'` mapped to `'N-ZA-Mn-za-m'`) to preserve case during rotation.

---

## Level 12 → Level 13

### Objective
Find the password stored in `data.txt`, which is a sequence of nested compressed archives and hexdumps.

### Commands Used
```bash
mktemp -d
cp ~/data.txt .
xxd -r data.txt data.bin
file data.bin
mv data.bin data.gz && gunzip data.gz
file data
mv data data.bz2 && bunzip2 data.bz2
file data
mv data data.gz && gunzip data.gz
file data
mv data data.tar && tar -xf data.tar
file data5.bin
mv data5.bin data5.tar && tar -xf data5.tar
file data6.bin
mv data6.bin data6.bz2 && bunzip2 data6.bz2
file data6
mv data6 data6.tar && tar -xf data6.tar
file data8.bin
mv data8.bin data8.gz && gunzip data8.gz
file data8
cat data8
```

### Key Learnings
- **Hexdump Reconstruction (`xxd -r`):** Reversing a hexdump back into raw binary bytes (`-r` / `-revert`).
- **Magic Bytes & File Inspection (`file`):** Unix doesn't rely on file extensions; the `file` command inspects internal header signatures (magic bytes) to identify true archive types (`gzip`, `bzip2`, `tar`).
- **Recursive Archive Peeling:** Dealing with nested layers of compression by systematically identifying, renaming with the appropriate extension, and decompressing/extracting layer by layer.
- **Secure Temporary Directories (`mktemp -d`):** Creating isolated scratch spaces in `/tmp` to prevent workspace clutter when unpacking complex archives.

---

## Level 13 → Level 14

### Objective
Authenticate as user `bandit14` using the provided SSH private key stored in `sshkey.private` to read the password from `/etc/bandit_pass/bandit14`.

### Commands Used
```bash
# On local machine / client
chmod 600 bandit14.key
ssh -i bandit14.key bandit14@bandit.labs.overthewire.org -p 2220
cat /etc/bandit_pass/bandit14
```

### Key Learnings
- **Asymmetric SSH Keys:** Using private key files (`-i`) instead of passwords for cryptographic server authentication.
- **Strict Private Key Permissions (`chmod 600`):** OpenSSH clients reject private keys that are readable by group or others to prevent credential theft. Permissions must be strictly set to read/write for owner only (`600`).
- **Local Client Routing:** OverTheWire blocks loopback SSH connections (`localhost`), requiring logins with private keys to be executed directly from your local machine/client rather than from inside another session.

---
