# Maximum Frequency Stack in Python

Pop the most frequent value, breaking ties by the most recent push.

## Worked test case

```python
import unittest
from solution import FreqStack

class Example(unittest.TestCase):
    def test_example(self):
        stack = FreqStack()
        for n in [5, 7, 5, 7, 4, 5]:
            stack.push(n)
        self.assertEqual([stack.pop() for _ in range(4)], [5, 7, 5, 4])
```

## Big O complexity

Expected amortized O(1) push and pop. O(n) storage for n outstanding pushes.

## Run the tests

```sh
python3 -m unittest -v
```
