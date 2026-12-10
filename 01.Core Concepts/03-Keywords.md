# Python Keywords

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
