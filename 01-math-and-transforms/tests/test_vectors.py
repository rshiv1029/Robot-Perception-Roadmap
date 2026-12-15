"""Tests for the from-scratch vector functions (add, scale, lin_comb).

Assumes your functions live in 01-math-and-transforms/src/vectors.py.
"""

import numpy as np
import pytest

from vectors import add, lin_comb, scale

RNG = np.random.default_rng(0)


# ---------- add ----------

def test_add_basic():
    assert add([1, 2], [3, 4]) == [4, 6]


@pytest.mark.parametrize("n", [1, 2, 3, 5, 10])
def test_add_matches_numpy(n):
    u = RNG.normal(size=n)
    v = RNG.normal(size=n)
    assert np.allclose(add(list(u), list(v)), u + v)


def test_add_length_mismatch_raises():
    with pytest.raises(ValueError):
        add([1, 2], [1, 2, 3])


def test_add_empty_vs_nonempty_raises():
    # The version that returned None silently would fail this test.
    with pytest.raises(ValueError):
        add([1, 2], [])
    with pytest.raises(ValueError):
        add([], [1, 2])


def test_add_two_empty_vectors():
    assert add([], []) == []


# ---------- scale ----------

def test_scale_basic():
    assert scale(3, [1, 2, 3]) == [3, 6, 9]


def test_scale_by_zero_and_negative():
    assert scale(0, [1, 2, 3]) == [0, 0, 0]
    assert scale(-1, [1, -2]) == [-1, 2]


@pytest.mark.parametrize("n", [1, 2, 3, 5, 10])
def test_scale_matches_numpy(n):
    c = float(RNG.normal())
    v = RNG.normal(size=n)
    assert np.allclose(scale(c, list(v)), c * v)


# ---------- lin_comb ----------

def test_lin_comb_standard_basis():
    assert lin_comb([2, 3], [[1, 0], [0, 1]]) == [2, 3]


def test_lin_comb_3d():
    vectors = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    assert lin_comb([4, -2, 7], vectors) == [4, -2, 7]


@pytest.mark.parametrize("dim", [2, 3, 5])
def test_lin_comb_matches_numpy(dim):
    k = 4  # number of vectors
    coeffs = RNG.normal(size=k)
    vectors = RNG.normal(size=(k, dim))
    expected = coeffs @ vectors  # sum of coeffs[i] * vectors[i]
    result = lin_comb(list(coeffs), [list(row) for row in vectors])
    assert np.allclose(result, expected)


def test_lin_comb_dependent_vectors():
    # (1, 2) and (2, 4) lie on the same line, so every combination does too.
    result = lin_comb([1, 2], [[1, 2], [2, 4]])
    assert result == [5, 10]
    assert result[1] == 2 * result[0]


def test_lin_comb_single_vector():
    assert lin_comb([3], [[1, -1]]) == [3, -3]


def test_lin_comb_length_mismatch_raises():
    with pytest.raises(ValueError):
        lin_comb([1, 2, 3], [[1, 0], [0, 1]])


def test_lin_comb_no_vectors_raises():
    with pytest.raises(ValueError):
        lin_comb([], [])


def test_lin_comb_vector_dimension_mismatch_raises():
    # add() should catch vectors of different dimensions.
    with pytest.raises(ValueError):
        lin_comb([1, 1], [[1, 2], [1, 2, 3]])