# OverTheWire Bandit: Levels 11 to 15 Writeup

> **Domain:** Linux Command Line, Character Translation, ROT13 Ciphers, Hexdumps, and Recursive Compressed Archives  
> **Author:** Emmanuel | Secure AI Engineering Learning Path  

---

## Overview

Continuing the OverTheWire Bandit wargame journey, Levels 11 through 15 expand our Unix command-line mastery into character-level stream manipulation (`tr`), decryption ciphers (ROT13), hexadecimal reconstruction (`xxd`), file signature inspection (`file`), and recursive compressed archive analysis (`gzip`, `bzip2`, `tar`).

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
