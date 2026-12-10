# Student Management System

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
