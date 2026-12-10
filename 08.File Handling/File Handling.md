# File Handling in Python

File handling lets a program store and retrieve data. Common text modes are:

| Mode | Meaning |
| --- | --- |
| `r` | Read an existing file |
| `w` | Write, replacing existing content |
| `a` | Append to the end |
| `x` | Create a new file and fail if it exists |
| `b` | Binary mode |
| `t` | Text mode, the default |

## Reading and writing text

Use `with` so the file closes automatically:

```python
from pathlib import Path

path = Path("notes.txt")
path.write_text("Python\nFile handling\n", encoding="utf-8")
content = path.read_text(encoding="utf-8")
print(content)
```

The equivalent `open()` pattern is:

```python
with path.open("r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

Append without replacing existing content:

```python
with path.open("a", encoding="utf-8") as file:
    file.write("Safe and useful\n")
```

## Paths, directories, and errors

`pathlib.Path` supports `exists()`, `is_file()`, `is_dir()`, `mkdir()`, and
`rename()`. Handle missing files with `FileNotFoundError`.

```python
try:
    content = Path("missing.txt").read_text(encoding="utf-8")
except FileNotFoundError:
    print("The file does not exist.")
```

## JSON and binary data

```python
import json

user = {"name": "Alice", "active": True}
with Path("user.json").open("w", encoding="utf-8") as file:
    json.dump(user, file, indent=4)

with Path("user.json").open("r", encoding="utf-8") as file:
    loaded_user = json.load(file)
```

Use `write_bytes()` and `read_bytes()` for binary data.

The original lesson uses `tempfile.TemporaryDirectory()` so its examples do
not leave files in the project. The temporary directory and its example files
are removed automatically when the `with` block ends.
