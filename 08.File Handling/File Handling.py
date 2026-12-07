# File Handling
"""
File handling lets a Python program store and retrieve data from files.

Common file modes:
- r: read an existing file
- w: write a file, replacing existing content
- a: append to the end of a file
- x: create a new file and fail if it already exists
- b: binary mode
- t: text mode (the default)

Use with open(...) or Path.open(...) so the file closes automatically.
"""

import json
import tempfile
from pathlib import Path


# A temporary directory keeps this lesson's files separate from the project.
with tempfile.TemporaryDirectory() as temporary_directory:
    folder = Path(temporary_directory)
    text_file = folder / "notes.txt"

    # write_text() creates a file and writes text to it
    text_file.write_text("Python\nFile handling\n", encoding="utf-8")
    print(text_file.exists())
    # True

    # read_text() reads the complete file as a string
    content = text_file.read_text(encoding="utf-8")
    print(content)
    # Python
    # File handling

    # open() with the with statement closes the file automatically
    with text_file.open("r", encoding="utf-8") as file:
        content = file.read()
    print(content)

    # Read one line at a time
    with text_file.open("r", encoding="utf-8") as file:
        first_line = file.readline().strip()
    print(first_line)
    # Python

    # Read all lines into a list
    with text_file.open("r", encoding="utf-8") as file:
        lines = file.readlines()
    print(lines)
    # ['Python\n', 'File handling\n']

    # Iterate over a file line by line
    with text_file.open("r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())

    # append mode adds content without replacing existing content
    with text_file.open("a", encoding="utf-8") as file:
        file.write("Safe and useful\n")
    print(text_file.read_text(encoding="utf-8"))

    # writelines() writes multiple strings
    list_file = folder / "items.txt"
    with list_file.open("w", encoding="utf-8") as file:
        file.writelines(["Keyboard\n", "Mouse\n", "Monitor\n"])
    print(list_file.read_text(encoding="utf-8"))

    # Writing with Path.write_text() replaces existing content
    list_file.write_text("Updated item list\n", encoding="utf-8")
    print(list_file.read_text(encoding="utf-8"))

    # File paths can be inspected with pathlib
    print(text_file.name)
    print(text_file.suffix)
    print(text_file.parent.name)

    # Create a directory and a nested file
    reports_folder = folder / "reports"
    reports_folder.mkdir()
    report_file = reports_folder / "report.txt"
    report_file.write_text("Monthly report", encoding="utf-8")
    print(report_file.is_file())
    print(reports_folder.is_dir())

    # Rename a file
    renamed_file = folder / "renamed-report.txt"
    report_file.rename(renamed_file)
    print(renamed_file.exists())
    # True

    # Handle missing files safely
    missing_file = folder / "missing.txt"
    try:
        missing_file.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("The file does not exist.")

    # JSON files store structured data
    json_file = folder / "user.json"
    user = {"name": "Alice", "age": 21, "active": True}

    with json_file.open("w", encoding="utf-8") as file:
        json.dump(user, file, indent=4)

    with json_file.open("r", encoding="utf-8") as file:
        loaded_user = json.load(file)
    print(loaded_user["name"])
    # Alice

    # Binary files use bytes instead of strings
    binary_file = folder / "data.bin"
    binary_file.write_bytes(bytes([65, 66, 67]))
    print(binary_file.read_bytes())
    # b'ABC'

# The temporary directory and all example files are removed here.
