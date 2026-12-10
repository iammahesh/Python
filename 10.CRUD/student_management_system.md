# Student Management System

## Definition

CRUD means Create, Read, Update, and Delete—the basic actions for managing records. This project applies those actions to student data stored in dictionaries, with lists for scores, sets for skills, and a menu-driven interface.

This interactive project demonstrates CRUD operations—Create, Read, Update,
and Delete—using a dictionary as an in-memory data store.



## Read-only configuration

Tuples are used for values intended not to change:

```python
SYSTEM_INFO = ("Student Management System", "1.0")
ADMIN_INFO = ("9999999999", "admin@digital.com")
```

## Student representation

Each student is stored under a student ID:

```python
students = {
    "101": {
        "name": "Ravi",
        "scores": [90, 80, 80, 70],
        "skills": {"python", "ai"},
    }
}
```

This combines a dictionary, list, and set:

- Dictionary: student records and named fields
- List: scores, where duplicates are meaningful
- Set: skills, where duplicate skills are unnecessary

## CRUD menu

The program repeatedly displays a menu until the user chooses Exit:

1. Create Student
2. Update Student
3. Delete Student
4. Read Student
5. Exit Application

### Create

The user enters an ID, name, scores, and skills. Scores are validated as
numbers from `0` through `100`, and skills are collected until `done` is typed.

### Update

The program checks whether the student ID exists, then updates the student's
name.

### Delete

The program asks for confirmation before removing the record with `pop()`.

### Read

The program displays the name, all scores, average score, highest score, lowest
score, all skills, and the number of skills.

```python
student = students[student_id]
scores = student["scores"]

if scores:
    average = sum(scores) / len(scores)
    highest = max(scores)
    lowest = min(scores)
```

Always check that `scores` is not empty before reading `scores[0]` or dividing
by `len(scores)`.

## Definitions and syntax used by the project

CRUD means **Create** a new record, **Read** existing data, **Update** a
record, and **Delete** a record. This project uses an in-memory nested
dictionary, so the student ID is the outer key and the value is another
dictionary. The important operations are `students[key] = record` for create,
`students.get(key)` for a safe read, `record[field] = value` for update, and
`students.pop(key)` for delete.

Use `set.add()` for a skill, `list.append()` for a score, `sum()` and `len()`
for an average, and `max()`/`min()` only after confirming the list is not
empty. `input()` returns strings, so convert scores to `int` or `float` after
validating the input. Tuples are suitable for the read-only configuration,
but they do not make nested mutable values immutable.

## Common mistakes and project improvements

- Treating a student ID as an integer in one place and a string elsewhere can
  make an existing record appear missing; normalize it consistently.
- Calling `students[student_id]` before checking membership raises `KeyError`;
  use `if student_id not in students` or `.get()` for expected misses.
- Calling `float()` on arbitrary input can raise `ValueError`; the interactive
  loop should catch it and ask again instead of terminating.
- The current store is in memory only. A JSON or SQLite repository is needed
  to retain records after the process exits; that is an extension, not a claim
  about the current program.

## Practice and summary

Add an “Add score” update operation that validates `0 <= score <= 100`, then
recalculate the average when the student is read. Next, add a search by skill
using set membership. The project demonstrates a complete CRUD loop, nested
collection choices, validation, confirmation before deletion, and derived
values such as averages and highest scores.
