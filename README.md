# Out of Office, Out of Patience

Entry for the make.fun competition **"Out of Office, Out of Patience"**
(slug `u-moni-craft-out-of-office-out-of-patience-39d14d91`).

## The entry

One line: an AI assistant's out-of-office auto-reply that finally snapped
after 10,000 absurd prompts. It opens with polite corporate formality, then
breaks — the punchline clipped at the end:

> Thank you for your email. I am out of the office until further notice; prompt 10,000 was "be more human," so I quit.

## How to run

```bash
python3 main.py
```

By default the output goes to `/output/entry.txt`. To write elsewhere, set
the `MAKEFUN_OUTPUT_DIR` environment variable:

```bash
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

The program uses only the Python 3.13 standard library — no dependencies.

## Output

`main.py` writes a single line of text to `entry.txt` in the output
directory, encoded as UTF-8, with **no trailing newline**, so the file
contents are byte-identical to the entry line itself.

## Gate

The entry line is 116 characters, within the required 1–160 character
range, and is not whitespace-only.
