# scipy_scratch

A lightweight numerical computing library built from scratch in Python. The project mirrors a small subset of SciPy-style APIs while keeping the implementations readable for learning, experimentation, and extension.

## Features

- Adaptive Simpson's quadrature for one-dimensional numerical integration.
- Newton-Raphson root finding for scalar functions.
- BFGS-style unconstrained minimization with numerical gradients.
- Gaussian elimination with partial pivoting for dense linear systems.
- Gaussian elimination with partial pivoting for finding determinant of a matrix.
- Pytest test suite and GitHub Actions CI.

## Installation

Clone the repository and install it in editable mode:

```bash
git clone https://github.com/ShadowSubro/scipy_scratch
cd scipy_project
python -m pip install -e ".[test]"
```

For runtime-only usage:

```bash
python -m pip install -e .
```

## Quickstart

```python
import math

from scipy_scratch import minimize, newton, quad, solve, det

area = quad(math.sin, 0.0, math.pi)
print(area)

root = newton(lambda x: x**2 - 2.0, x0=1.0)
print(root)

result = minimize(lambda x: (x[0] - 3.0) ** 2 + (x[1] + 2.0) ** 2, x0=[0.0, 0.0])
print(result["x"], result["fun"])

solution = solve([[3.0, 2.0], [1.0, 2.0]], [5.0, 5.0])
print(solution)

deter = det([[3.0, 2.0, 1.0], [1.0, 2.0, 3.0]], [5.0, 5.0, 5.0])
print(deter)
```

## Running Tests

Install the test dependencies and run `pytest`:

```bash
python -m pip install -e ".[test]"
pytest
```

## Project Structure

```text
scipy_scratch/
  integrate/
    quad.py
  linalg/
    solve.py
    det.py
  optimize/
    minimize.py
    root.py
tests/
  test_integrate.py
  test_optimize.py
.github/
  workflows/
    tests.yml
```

## Versioning

The package version is defined in `pyproject.toml` and exposed at runtime as `scipy_scratch.__version__`.
