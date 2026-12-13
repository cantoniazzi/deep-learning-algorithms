"""Small, deterministic toy datasets used across the notebooks."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

_GATE_INPUTS = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)

_GATE_OUTPUTS: dict[str, list[int]] = {
    "and": [0, 0, 0, 1],
    "or": [0, 1, 1, 1],
    "nand": [1, 1, 1, 0],
    "nor": [1, 0, 0, 0],
    "xor": [0, 1, 1, 0],
}

LOGIC_GATES = tuple(_GATE_OUTPUTS)


def logic_gate(name: str) -> tuple[NDArray[np.float64], NDArray[np.int64]]:
    """Return the truth table of a two-input logic gate.

    Parameters
    ----------
    name : {"and", "or", "nand", "nor", "xor"}
        Gate name (case-insensitive).

    Returns
    -------
    X : ndarray of shape (4, 2)
    y : ndarray of shape (4,)
    """
    key = name.lower()
    if key not in _GATE_OUTPUTS:
        raise ValueError(f"Unknown gate {name!r}. Choose one of {LOGIC_GATES}.")
    return _GATE_INPUTS.copy(), np.array(_GATE_OUTPUTS[key], dtype=np.int64)


def make_linearly_separable(
    n_samples: int = 200,
    n_features: int = 2,
    margin: float = 0.1,
    random_state: int | None = None,
) -> tuple[NDArray[np.float64], NDArray[np.int64]]:
    """Sample points in ``[-1, 1]^d`` labeled by a random hyperplane.

    Points closer than ``margin`` to the hyperplane are discarded, so the data
    is guaranteed to be linearly separable with (at least) that margin.

    Returns
    -------
    X : ndarray of shape (n_samples, n_features)
    y : ndarray of shape (n_samples,)
    """
    if margin < 0:
        raise ValueError("margin must be non-negative.")
    rng = np.random.default_rng(random_state)
    normal = rng.normal(size=n_features)
    normal /= np.linalg.norm(normal)
    offset = rng.uniform(-0.2, 0.2)

    kept: list[NDArray[np.float64]] = []
    n_kept = 0
    while n_kept < n_samples:
        candidates = rng.uniform(-1.0, 1.0, size=(n_samples, n_features))
        distance = candidates @ normal + offset
        accepted = candidates[np.abs(distance) >= margin]
        kept.append(accepted)
        n_kept += len(accepted)

    X = np.vstack(kept)[:n_samples]
    y = (X @ normal + offset > 0).astype(np.int64)
    return X, y
