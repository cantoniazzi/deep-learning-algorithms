"""Rosenblatt's perceptron, implemented from scratch with NumPy."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray


class Perceptron:
    """Single-layer perceptron for binary classification (Rosenblatt, 1958).

    The model computes ``z = w·x + b`` and predicts ``1`` if ``z >= 0`` else ``0``.
    Weights are updated online, one sample at a time, with the perceptron rule::

        w <- w + η (y - ŷ) x
        b <- b + η (y - ŷ)

    Parameters
    ----------
    learning_rate : float, default=0.1
        Step size ``η`` of the update rule.
    n_epochs : int, default=100
        Maximum number of passes over the training set. Training stops earlier
        if an epoch finishes without any misclassification.
    shuffle : bool, default=True
        Whether to shuffle the samples at the start of every epoch.
    random_state : int or None, default=None
        Seed for weight initialization and shuffling.

    Attributes
    ----------
    weights_ : ndarray of shape (n_features,)
        Learned weights ``w``.
    bias_ : float
        Learned bias ``b``.
    errors_ : list of int
        Number of misclassified samples (i.e. weight updates) in each epoch.
    converged_ : bool
        ``True`` if an epoch finished with zero errors.
    """

    def __init__(
        self,
        learning_rate: float = 0.1,
        n_epochs: int = 100,
        shuffle: bool = True,
        random_state: int | None = None,
    ) -> None:
        if learning_rate <= 0:
            raise ValueError("learning_rate must be positive.")
        if n_epochs < 1:
            raise ValueError("n_epochs must be at least 1.")
        self.learning_rate = learning_rate
        self.n_epochs = n_epochs
        self.shuffle = shuffle
        self.random_state = random_state

    def fit(self, X: ArrayLike, y: ArrayLike) -> Perceptron:
        """Train the perceptron.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training samples.
        y : array-like of shape (n_samples,)
            Binary targets with values in ``{0, 1}``.
        """
        X, y = self._validate_training_data(X, y)
        rng = np.random.default_rng(self.random_state)

        # Small random weights break symmetry; the bias starts at zero.
        self.weights_ = rng.normal(loc=0.0, scale=0.01, size=X.shape[1])
        self.bias_ = 0.0
        self.errors_: list[int] = []
        self.converged_ = False

        for _ in range(self.n_epochs):
            order = rng.permutation(len(X)) if self.shuffle else np.arange(len(X))
            errors = 0
            for i in order:
                update = self.learning_rate * (y[i] - self._predict_one(X[i]))
                if update != 0.0:
                    self.weights_ += update * X[i]
                    self.bias_ += update
                    errors += 1
            self.errors_.append(errors)
            if errors == 0:
                self.converged_ = True
                break

        return self

    def net_input(self, X: ArrayLike) -> NDArray[np.float64]:
        """Return the pre-activation ``z = Xw + b``."""
        self._check_is_fitted()
        return np.asarray(X, dtype=float) @ self.weights_ + self.bias_

    def predict(self, X: ArrayLike) -> NDArray[np.int64]:
        """Predict class labels (``0`` or ``1``) for each sample in ``X``."""
        return np.where(self.net_input(X) >= 0.0, 1, 0)

    def score(self, X: ArrayLike, y: ArrayLike) -> float:
        """Return the accuracy on ``(X, y)``."""
        return float(np.mean(self.predict(X) == np.asarray(y)))

    def _predict_one(self, x: NDArray[np.float64]) -> int:
        return 1 if x @ self.weights_ + self.bias_ >= 0.0 else 0

    def _check_is_fitted(self) -> None:
        if not hasattr(self, "weights_"):
            raise RuntimeError("This Perceptron is not fitted yet. Call `fit` first.")

    @staticmethod
    def _validate_training_data(
        X: ArrayLike, y: ArrayLike
    ) -> tuple[NDArray[np.float64], NDArray[np.int64]]:
        X = np.asarray(X, dtype=float)
        y = np.asarray(y)
        if X.ndim != 2:
            raise ValueError(f"X must be 2-dimensional, got shape {X.shape}.")
        if y.ndim != 1 or len(y) != len(X):
            raise ValueError("y must be 1-dimensional with one label per sample in X.")
        if not np.isin(y, [0, 1]).all():
            raise ValueError("y must contain only the labels 0 and 1.")
        return X, y.astype(np.int64)

    def __repr__(self) -> str:
        return (
            f"Perceptron(learning_rate={self.learning_rate}, n_epochs={self.n_epochs}, "
            f"shuffle={self.shuffle}, random_state={self.random_state})"
        )
