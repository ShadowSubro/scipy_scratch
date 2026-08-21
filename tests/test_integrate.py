import math

import pytest

from scipy_scratch import quad


def test_quad_integrates_polynomial():
    result = quad(lambda x: x**4, 0.0, 1.0, tol=1e-10)

    assert result == pytest.approx(0.2, abs=1e-8)


def test_quad_integrates_sine_over_half_period():
    result = quad(math.sin, 0.0, math.pi, tol=1e-10)

    assert result == pytest.approx(2.0, abs=1e-8)


def test_quad_integrates_constant_function():
    result = quad(lambda x: 3.5, -2.0, 4.0)

    assert result == pytest.approx(21.0)
