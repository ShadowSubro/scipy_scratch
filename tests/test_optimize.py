import numpy as np
import pytest

from scipy_scratch import minimize


def test_minimize_finds_quadratic_minimum():
    def objective(x):
        return (x[0] - 3.0) ** 2 + (x[1] + 2.0) ** 2

    result = minimize(objective, x0=[0.0, 0.0], tol=1e-7)

    assert np.allclose(result["x"], np.array([3.0, -2.0]), atol=1e-4)
    assert result["fun"] == pytest.approx(0.0, abs=1e-8)


def test_minimize_accepts_numpy_initial_guess():
    def objective(x):
        return (x[0] + 1.5) ** 2

    result = minimize(objective, x0=np.array([4.0]), tol=1e-7)

    assert result["x"] == pytest.approx(np.array([-1.5]), abs=1e-4)
    assert result["fun"] == pytest.approx(0.0, abs=1e-8)
