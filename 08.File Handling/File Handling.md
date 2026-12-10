# File Handling in Python

## Definition

File handling lets a program store and retrieve data outside its process. A
file has a path, content, and (for text files) an encoding. Python's open() and
pathlib.Path APIs provide file access; the with statement ensures an open file
is closed even when an exception occurs.



## Modes and the open() API

Common text modes are:

| Mode | Meaning |
| --- | --- |
| r | Read an existing file; this is the default |
| w | Write, replacing existing content or creating the file |
| a | Append to the end, creating the file if needed |
| x | Create a new file and fail if it already exists |
| b | Binary mode; combine with another mode, such as rb or wb |
| t | Text mode; the default, such as rt or wt |
| + | Update mode; allow both reading and writing, such as r+ |

The general form is open(path, mode="r", encoding=None, newline=None). Use an
explicit encoding such as UTF-8 for text. Do not pass encoding for binary mode.
w is destructive, so use x when overwriting an existing file should be
prevented.

## Reading and writing text with Path

Path.write_text() and Path.read_text() are convenient for complete small files.
They open, perform the operation, and close the file for you.

```python
from pathlib import Path

path = Path("notes.txt")
path.write_text("Python\nFile handling\n", encoding="utf-8")
content = path.read_text(encoding="utf-8")
print(content)
```

For larger files, stream the content with open() and iterate line by line:

```python
with path.open("r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

For targeted reads, use readline() or readlines(); writelines() writes an
iterable of strings, so include newline characters yourself:

```python
with path.open("r", encoding="utf-8") as file:
    first_line = file.readline().strip()

with path.open("w", encoding="utf-8") as file:
    file.writelines(["Keyboard\n", "Mouse\n", "Monitor\n"])
```

Other useful file-object methods are .read(size), .readline(), .readlines(),
.write(text), .writelines(iterable), .tell(), and .seek(position).
readlines() loads every line into memory, while iteration is usually better for
a large file. strip() removes surrounding whitespace, including the newline; it
is not required when preserving exact content.

Append without replacing existing content:

```python
with path.open("a", encoding="utf-8") as file:
    file.write("Safe and useful\n")
```

## Paths and directories

pathlib.Path is portable and composes paths without manually joining / or \\\\.
Important methods and properties include exists(), is_file(), is_dir(), name,
suffix, parent, mkdir(), iterdir(), glob(), rename(), and unlink(). Use
mkdir(parents=True, exist_ok=True) when creating nested directories safely.

```python
reports = Path("reports")
reports.mkdir(parents=True, exist_ok=True)
for report in reports.glob("*.txt"):
    print(report.name)
```

Renaming is also a path operation:

```python
report_file = reports / "report.txt"
report_file.write_text("Monthly report", encoding="utf-8")
renamed_file = reports / "renamed-report.txt"
report_file.rename(renamed_file)
print(renamed_file.exists())
```

Prefer Path objects over string concatenation, and use absolute paths only when
the program truly needs a fixed location. Relative paths are resolved from the
process's current working directory, which may differ from the directory
containing the Python file.

## Errors and safe handling

Handle only the errors you can meaningfully recover from. Common exceptions
include FileNotFoundError, FileExistsError, PermissionError,
IsADirectoryError, and UnicodeDecodeError for text read with the wrong
encoding.

```python
try:
    content = Path("missing.txt").read_text(encoding="utf-8")
except FileNotFoundError:
    print("The file does not exist.")
```

Check-then-use code such as if path.exists(): path.read_text() can still race
with another process. When appropriate, attempt the operation and handle its
exception instead. Never silently ignore permission or data-format errors.

## JSON and binary data

JSON stores structured values such as dictionaries, lists, strings, numbers,
booleans, and None. Use json.dump()/json.load() with file objects, or
json.dumps()/json.loads() with strings.

```python
import json

user = {"name": "Alice", "active": True}
with Path("user.json").open("w", encoding="utf-8") as file:
    json.dump(user, file, indent=4)

with Path("user.json").open("r", encoding="utf-8") as file:
    loaded_user = json.load(file)
```

Use write_bytes() and read_bytes() for binary data such as images or archives.
Binary reads and writes use bytes, not str:

```python
binary_path = Path("data.bin")
binary_path.write_bytes(bytes([65, 66, 67]))
print(binary_path.read_bytes())  # b'ABC'
```

## Temporary files and common mistakes

Use tempfile.TemporaryDirectory() for examples and tests so temporary files are
removed automatically when the with block ends. Avoid writing lessons or tests
into a real project file unless that change is intentional.

Common mistakes include:

- Using w when a or x was intended, accidentally losing data.
- Omitting encoding="utf-8" for text and relying on a machine-specific default.
- Forgetting with, leaving a file open or buffered.
- Mixing str and bytes; encode/decode explicitly when converting.
- Assuming a relative path is relative to the script rather than the current
  working directory.
- Loading a huge file with .read() when streaming would use less memory.

## Practice and summary

Create a temporary directory, write three lines to a text file, read them with
iteration, append a fourth line, and save a small dictionary as JSON. Verify
exists() and is_file(), then handle a missing file. Choose text or binary mode
deliberately, use Path for path operations, and close resources with with.
