# Running a Custom Module

Import a module by its filename without the `.py` extension:

```python
import fibo

fibo.fib(100)
print(fibo.fib2(100))
```

Other import forms are possible:

```python
from fibo import fib, fib2
from fibo import fib as fibonacci
```

`dir(fibo)` lists names available in the imported module. `fibo.__name__`
contains the module's name.
