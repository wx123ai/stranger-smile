# How this entry was checked

## Compile

```bash
python3 -m py_compile main.py
```

Finishes silently, with no errors.

## Run twice, compare bytes

```bash
rm -rf /tmp/out-smile-1 /tmp/out-smile-2
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-smile-1 python3 main.py
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-smile-2 python3 main.py
cmp /tmp/out-smile-1/entry.txt /tmp/out-smile-2/entry.txt
```

`cmp` stays quiet: the two outputs are byte-identical. `main.py`
writes a fixed string only — no clock, no random numbers, no
downloads — so the same source always yields the same text.

## Gate

```bash
python3 -c "t=open('/tmp/out-smile-1/entry.txt',encoding='utf-8').read(); print(len(t), repr(t))"
wc -c /tmp/out-smile-1/entry.txt
```

The entry is one line, 159 characters, inside the required 1–280
character range, with no trailing newline, no links, and no wallet
addresses. It is a single sentence (one closing full stop).

## Read-back check

After writing the files, the entry was read back from disk and
compared against the sentence in `main.py` to confirm the committed
text is exactly what the program writes.
