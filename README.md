# hash-scanner# SHA-256 Hash Scanner

A beginner-friendly Python CLI tool that calculates a local file's SHA-256 hash and checks it against a dictionary of known test hashes.

## Features
- Reads files in binary mode (`rb`) for consistent hashing across operating systems
- Compares the SHA-256 fingerprint against a local hash dictionary
- Handles missing files cleanly with `FileNotFoundError`

## Usage
```bash
py hash_scanner.py
```
Enter a filename (for example, test.txt) to print its SHA-256 hash and check for a match.

Notes

Uses a harmless test hash (hello) instead of live malware signatures.
