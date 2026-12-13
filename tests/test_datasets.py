import numpy as np
import pytest

from dlab.datasets import LOGIC_GATES, logic_gate, make_linearly_separable


@pytest.mark.parametrize("gate", LOGIC_GATES)
def test_logic_gate_shapes(gate):
    X, y = logic_gate(gate)
    assert X.shape == (4, 2)
    assert y.shape == (4,)


def test_logic_gate_truth_tables():
    _, y_and = logic_gate("AND")
    _, y_xor = logic_gate("xor")
    np.testing.assert_array_equal(y_and, [0, 0, 0, 1])
    np.testing.assert_array_equal(y_xor, [0, 1, 1, 0])


def test_unknown_gate_raises():
    with pytest.raises(ValueError, match="Unknown gate"):
        logic_gate("xnor")


def test_make_linearly_separable_shapes_and_labels():
    X, y = make_linearly_separable(n_samples=150, n_features=3, random_state=0)
    assert X.shape == (150, 3)
    assert y.shape == (150,)
    assert set(np.unique(y)) == {0, 1}


def test_make_linearly_separable_is_deterministic():
    X1, y1 = make_linearly_separable(random_state=3)
    X2, y2 = make_linearly_separable(random_state=3)
    np.testing.assert_array_equal(X1, X2)
    np.testing.assert_array_equal(y1, y2)
