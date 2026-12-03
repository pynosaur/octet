# octet

Hex dump of any file or stream, byte by byte. Each row shows the offset, the bytes in hexadecimal, and the printable ASCII text. Every file is bytes, so octet reads anything. Pure Python, stdlib only.

Version: 0.1.0

## Install

```bash
pget install octet
```

## Usage

```bash
octet photo.png              # Dump a whole file
octet -n 64 photo.png        # First 64 bytes (the header)
octet -s 0x100 -n 32 a.bin   # 32 bytes starting at offset 0x100
octet -w 8 notes.txt         # Narrow rows of 8 bytes
echo hello | octet           # Dump a pipe
```

## Options

```
-h, --help        Show help message
-v, --version     Show version information
-n BYTES          Dump only this many bytes
-s OFFSET         Skip this many bytes first
-w WIDTH          Bytes per row (default: 16)
```

## Output

Rows of: 8 digit hex offset, hex bytes, ASCII column between pipes. Non-printable bytes show as a dot. Exit code 0 on success, 1 on errors.

## Notes

- Numbers accept decimal or 0x hexadecimal.
- Use - as the file name to read standard input.
- Born from see: same file, seen as raw bytes.

## Tests

```bash
python -m unittest discover -s test -v
```
