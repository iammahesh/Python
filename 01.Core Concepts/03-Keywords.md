# Python Keywords

## Definition

Keywords are reserved words with built-in meaning in Python's syntax, so they cannot be used as ordinary variable, function, or class names. This lesson covers common keywords and how to inspect the complete list for a Python version.

Keywords are reserved words with special meaning in Python. They cannot be
used as variable, function, or class names.

Examples include `if`, `else`, `for`, `while`, `def`, `class`, `True`, `False`,
and `None`.



## Display all keywords

Python's `keyword` module provides the complete list for the installed Python
version:

```python
import keyword

print(keyword.kwlist)
```

## Invalid examples

```python
# class = "Python"  # Invalid: class is a keyword
# if = True          # Invalid: if is a keyword
```

Use a descriptive alternative instead:

```python
class_name = "Python"
condition_is_true = True
```

The keyword list can change between Python versions, so use `keyword.kwlist`
when you need the exact list for your environment.

## Definition and categories

A keyword is reserved by the language grammar, so it cannot be used as an
ordinary identifier. Some keywords control flow (`if`, `for`, `while`), some
define program structure (`def`, `class`, `import`), and others represent
values or operators (`True`, `False`, `None`, `and`, `in`).

`keyword.iskeyword()` is useful when validating a name:

```python
import keyword

print(keyword.iskeyword("class"))  # True
print(keyword.iskeyword("class_name"))  # False
```

## Common mistakes

- Adding an underscore does not make the keyword itself available: use
  `class_name`, not `class`.
- `True`, `False`, and `None` are capitalized exactly as shown.
- Do not memorize a fixed list for every Python release; query the interpreter
  when tooling needs an exact answer.

## Practice and summary

Use `keyword.kwlist` to group the keywords you recognize into flow control,
definitions, and values. Keywords have grammar-defined meaning and must be
spelled and capitalized exactly.
