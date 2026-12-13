import numpy as np
import pytest

from dlab.datasets import logic_gate, make_linearly_separable
from dlab.models import Perceptron


@pytest.mark.parametrize("gate", ["and", "or", "nand", "nor"])
def test_learns_linearly_separable_gates(gate):
    X, y = logic_gate(gate)
    model = Perceptron(learning_rate=0.1, n_epochs=100, random_state=0).fit(X, y)

    assert model.converged_
    assert model.score(X, y) == 1.0
    assert model.errors_[-1] == 0


def test_cannot_learn_xor():
    X, y = logic_gate("xor")
    model = Perceptron(n_epochs=200, random_state=0).fit(X, y)

    assert not model.converged_
    assert model.score(X, y) < 1.0
    assert len(model.errors_) == 200


def test_converges_on_separable_data():
    X, y = make_linearly_separable(n_samples=300, margin=0.05, random_state=42)
    model = Perceptron(n_epochs=1000, random_state=0).fit(X, y)

    assert model.converged_
    assert model.score(X, y) == 1.0


def test_is_reproducible_with_same_seed():
    X, y = make_linearly_separable(random_state=1)
    a = Perceptron(random_state=7).fit(X, y)
    b = Perceptron(random_state=7).fit(X, y)

    np.testing.assert_array_equal(a.weights_, b.weights_)
    assert a.bias_ == b.bias_
    assert a.errors_ == b.errors_


def test_predict_returns_binary_labels_with_right_shape():
    X, y = logic_gate("and")
    pred = Perceptron(random_state=0).fit(X, y).predict(X)

    assert pred.shape == (4,)
    assert set(np.unique(pred)) <= {0, 1}


def test_predict_before_fit_raises():
    with pytest.raises(RuntimeError, match="not fitted"):
        Perceptron().predict([[0.0, 1.0]])


@pytest.mark.parametrize(
    ("X", "y"),
    [
        ([0.0, 1.0], [0, 1]),  # X is 1-D
        ([[0.0], [1.0]], [0, 1, 1]),  # length mismatch
        ([[0.0], [1.0]], [-1, 1]),  # labels outside {0, 1}
    ],
)
def test_invalid_training_data_raises(X, y):
    with pytest.raises(ValueError):
        Perceptron().fit(X, y)


@pytest.mark.parametrize("kwargs", [{"learning_rate": 0}, {"n_epochs": 0}])
def test_invalid_hyperparameters_raise(kwargs):
    with pytest.raises(ValueError):
        Perceptron(**kwargs)
