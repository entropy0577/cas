# cas

A small Computer Algebra System (CAS) written in pure Python.

> **Status:** Early work in progress — currently defining the core symbolic expression tree.

## Current Implementation

`src/expr.py` defines an immutable, slotted expression AST (`Expr`) with no external dependencies:

- **Atoms:** `Integer`, `Rational` (canonical reduced fractions via `Rational.from_ints`), `Symbol`, `Constant` (`e`, `pi`, `i`), and `Undefined`
- **Operations:** `Add`, `Mul`, `Sub`, `Div`, `Neg`, `Pow`, and `Factorial`
- **Functions:** `Func` for symbolic function applications (e.g., `sin(x)`)

## Project Structure

```text
.
├── main.py         # Entry point
├── pyproject.toml  # Project configuration
└── src/
    └── expr.py     # Core expression AST types
```

## Requirements

- Python 3.14+
- No external dependencies

## Example

```python
from src.expr import Add, Integer, Mul, Pow, Rational, Symbol

x = Symbol("x")
# Represents (1/2) * x^2 + 3
expr = Add((
    Mul((Rational.from_ints(1, 2), Pow(x, Integer(2)))),
    Integer(3),
))
```

## Planned Features

- Expression parsing and pretty-printing
- Automatic canonicalization and algebraic simplification
- Symbolic differentiation and substitution
- Basic equation solving
