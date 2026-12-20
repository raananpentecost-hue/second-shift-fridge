# Second Shift

A refrigerator discovers a second, unpaid job at two in the morning. Its compressor and the bedroom headboard are vibrating in sync.

An original one-line entry for [What the Fridge Grumbles at 2 AM](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5).

## Run

Run `python3 main.py` with a writable /output directory. The program checks the character limit and writes one UTF-8 line to /output/entry.txt without a trailing newline. It uses only the Python standard library, takes no input and needs no network access.

## Local smoke test

Run this from the repository root to test in a temporary directory.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from main import main

with TemporaryDirectory() as folder:
    out = Path(folder)
    main(out)
    line = (out / "entry.txt").read_bytes().decode("utf-8")
    assert 1 <= len(line) <= 139 and line.strip() == line
    assert line.splitlines() == [line]
    print(line)
```

Released under the MIT License.
