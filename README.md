# tree-tally

Summarize file counts and byte totals by extension.

Requires Python 3.11 or newer. Clone this repository and run the CLI from its root.

## Example

**`sample/a.TXT`**

```text
text
```

**`sample/nested/b.txt`**

```text
ok
```

**`sample/LICENSE`**

```text
MIT
```

```sh
cd examples
python3 ../cli.py sample
```

```text
.txt 2 files 8 bytes
(none) 1 files 4 bytes
```

Counts regular files recursively, skips symbolic links, and groups extensions case-insensitively. Only the final suffix is used, so archive.tar.gz is grouped under .gz.

## Tests

```sh
python3 -m unittest -v
```

MIT license.
