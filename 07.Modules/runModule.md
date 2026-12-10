# Running a Custom Module

## Definition

Running a custom module means importing a project file and using the functions,
classes, or constants it defines. Import the filename without the .py
extension. The file must be in the current directory, an installed package, or
another location on Python's module search path.

```python
import fibo

fibo.fib(100)
print(fibo.fib2(100))
```

Importing executes the module's top-level definitions once, then exposes them
through the module object. Keep demonstration or command-line code behind
if __name__ == "__main__": in the imported file.



## Import forms and aliases

Other import forms are possible:

```python
from fibo import fib, fib2
from fibo import fib as fibonacci
```

The first form binds fib and fib2 directly; the second binds the imported
function under the local name fibonacci. Direct imports are concise, while
import fibo makes the module boundary visible and avoids many name clashes.

The source examples also show these equivalent import styles:

```python
from fibo import fib, fib2
from fibo import fib as fibonacci

fib(100)
print(fib2(100))
```

## Inspecting a module

dir(fibo) lists names available on the imported module, including its functions
and imported attributes. fibo.__name__ contains the module's import name, and
fibo.__file__ usually identifies the source file that Python loaded.

```python
print(dir(fibo))
print(fibo.__name__)
print(fibo.__file__)
```

help(fibo) displays documentation when functions and modules have docstrings.
Names beginning with an underscore are conventionally internal and should not
normally be treated as public API.

## Common mistakes

- Writing import fibo.py instead of import fibo.
- Running the file from a directory where fibo.py is not importable.
- Importing a function with from fibo import fib and then incorrectly calling
  fibo.fib() without also importing the module object.
- Creating a local module with the same name as a third-party or standard
  library module.
- Forgetting that an import can execute top-level code in the target module.

## Practice and summary

Run the example from the directory containing fibo.py, inspect dir(fibo), and
print the module's __name__ and __file__. Try both qualified and direct imports,
then choose the form that makes ownership and dependencies clearest.
