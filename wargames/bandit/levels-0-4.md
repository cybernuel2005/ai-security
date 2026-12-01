# OverTheWire Bandit: Levels 0 to 4 Writeup

> **Domain:** Linux Command Line, Filesystem Navigation, and Basic Permissions  
> **Author:** Emmanuel | Secure AI Engineering Learning Path  

---

## Overview

OverTheWire Bandit is a classic wargame designed to teach foundational Linux command-line skills. Below are the documentation and solutions for **Levels 0 through 4**, focusing on SSH connectivity, hidden files, special character handling, and file type analysis.

---

## Level 0 → Level 1

### Objective
Log into the game using SSH and retrieve the password for the next level stored in a file named `readme` in the home directory.

### Commands Used
```bash
ssh bandit0@bandit.labs.overthewire.org -p 2220
cat readme
```

### Key Learnings
- **SSH (Secure Shell):** Connecting to a remote server using a specified username, port (`-p 2220`), and hostname.
- **`cat` command:** Concatenating and displaying file contents to standard output.

---

## Level 1 → Level 2

### Objective
Find the password for the next level stored in a file located in the home directory named `-` (hyphen).

### Challenge & Solution
In Linux shell syntax, a single hyphen (`-`) often represents standard input (stdin). Passing `-` directly to `cat` causes it to hang waiting for input rather than reading the file named `-`.

To explicitly tell the shell and `cat` to treat `-` as a file path, we use relative path notation (`./`):
```bash
cat ./-
```

### Key Learnings
- **Special Filenames:** Handling files whose names conflict with command flags or syntax tokens by using explicit path prefixes (`./`).

---

## Level 2 → Level 3

### Objective
Retrieve the password from a file located in the home directory that has spaces in its filename (`spaces in this filename`).

### Commands Used
```bash
cat "spaces in this filename"
# Alternatively using escaping:
cat spaces\ in\ this\ filename
```

### Key Learnings
- **Quoting and Escaping:** Spaces act as argument separators in the Linux shell. Wrapping filenames in double quotes (`" "`) or escaping spaces with a backslash (`\`) ensures the shell interprets the entire string as a single filename argument.

---

## Level 3 → Level 4

### Objective
Find the password stored in a hidden file located within the `inhere` directory.

### Challenge & Solution
Files starting with a dot (`.`) are hidden by default in Linux file listings. Standard `ls` won't show them; we must use the `-a` (all) flag combined with `-l` (long listing).

```bash
cd inhere
ls -la
cat .hidden
```

### Key Learnings
- **Hidden Files:** Dotfiles (`.filename`) are standard in Linux configuration and storage. The `ls -a` flag reveals them.

---

## Level 4 → Level 5

### Objective
Find the password stored in the only human-readable file inside the `inhere` directory.

### Challenge & Solution
Listing the `inhere` directory shows several files (`-file00`, `-file01`, etc.), most of which contain binary data. We can inspect file types using the `file` command:

```bash
cd inhere
file ./*
cat .file07
```

### Key Learnings
- **`file` utility:** Determines file types by inspecting magic numbers rather than relying on file extensions. Essential for identifying human-readable text files among binary junk.

---
