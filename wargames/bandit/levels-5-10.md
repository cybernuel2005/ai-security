# OverTheWire Bandit: Levels 5 to 10 Writeup

> **Domain:** Linux Command Line, Advanced File Searching, Text Streams, and Encoding  
> **Author:** Emmanuel | Secure AI Engineering Learning Path  

---

## Overview

Continuing the OverTheWire Bandit wargame journey, Levels 5 through 10 elevate our Linux engineering toolkit from basic file navigation to advanced attribute searching, error stream redirection, pattern matching, data sorting pipelines, binary string extraction, and base64 decoding.

---

## Level 5 → Level 6

### Objective
Find the password stored in a file somewhere under the `inhere` directory that is human-readable, exactly 1033 bytes in size, and not executable.

### Commands Used
```bash
cd inhere
find . -size 1033c ! -executable
cat ./maybehere07/.file2
```

### Key Learnings
- **`find` utility:** Recursively searches directories based on metadata rather than file names.
- **`-size 1033c`:** Scans for files of exact byte size (`c` stands for bytes/characters).
- **`! -executable`:** Excludes executable programs and scripts (`!` represents logical NOT).

---

## Level 6 → Level 7

### Objective
Find the password stored somewhere on the server owned by user `bandit7`, group `bandit6`, and exactly 33 bytes in size.

### Commands Used
```bash
find / -user bandit7 -group bandit6 -size 33c 2>/dev/null
cat /var/lib/dpkg/info/bandit7.password
```

### Key Learnings
- **Root Search (`/`):** Searching the entire system filesystem rather than just the local working directory.
- **Standard Error Redirection (`2>/dev/null`):** Suppressing noisy `Permission denied` errors by redirecting file descriptor 2 (stderr) into the Linux null device (`/dev/null`).

---

## Level 7 → Level 8

### Objective
Find the password stored in `data.txt` right next to the word `millionth`.

### Commands Used
```bash
grep millionth data.txt
```

### Key Learnings
- **`grep` (Global Regular Expression Print):** Fast and powerful utility for searching text patterns and lines matching specific keywords within files.

---

## Level 8 → Level 9

### Objective
Find the password stored in `data.txt`, which is the only line of text that occurs only once in the entire file.

### Commands Used
```bash
sort data.txt | uniq -u
```

### Key Learnings
- **Piping (`|`):** Passes output from one command directly into another in-memory without temporary files.
- **`sort`:** Orders lines alphabetically so that identical duplicate lines sit adjacent to each other.
- **`uniq -u`:** Filters sorted streams to display exclusively unique lines that appear only once.

---

## Level 9 → Level 10

### Objective
Find the password stored in `data.txt` inside one of the human-readable strings, preceded by several `=` characters.

### Commands Used
```bash
strings data.txt | grep =
```

### Key Learnings
- **`strings`:** Extracts human-readable ASCII text sequences from binary/executable files that would otherwise mangle the terminal.

---

## Level 10 → Level 11

### Objective
Find the password stored in `data.txt`, which contains base64-encoded data.

### Commands Used
```bash
base64 -d data.txt
```

### Key Learnings
- **Base64 Encoding:** A binary-to-text encoding scheme used to represent binary data in ASCII format. Decoded using `base64 -d` (`--decode`).
