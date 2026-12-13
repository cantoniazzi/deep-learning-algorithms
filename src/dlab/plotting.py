"""Plotting helpers shared by the notebooks."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.colors import ListedColormap
from matplotlib.ticker import MaxNLocator
from numpy.typing import ArrayLike

# Okabe–Ito colorblind-safe palette.
CLASS_COLORS = ("#0072B2", "#E69F00")
CLASS_MARKERS = ("o", "s")


class Classifier(Protocol):
    def predict(self, X: ArrayLike) -> np.ndarray: ...


def plot_decision_boundary(
    model: Classifier,
    X: ArrayLike,
    y: ArrayLike,
    ax: Axes | None = None,
    title: str | None = None,
    feature_names: Sequence[str] = ("$x_1$", "$x_2$"),
    padding: float = 0.5,
    resolution: int = 300,
) -> Axes:
    """Plot the decision regions of a binary classifier on 2-D data."""
    X = np.asarray(X, dtype=float)
    y = np.asarray(y)
    if X.shape[1] != 2:
        raise ValueError("plot_decision_boundary only supports 2 features.")
    if ax is None:
        _, ax = plt.subplots(figsize=(5, 4))

    x_min, x_max = X[:, 0].min() - padding, X[:, 0].max() + padding
    y_min, y_max = X[:, 1].min() - padding, X[:, 1].max() + padding
    xx, yy = np.meshgrid(
        np.linspace(x_min, x_max, resolution), np.linspace(y_min, y_max, resolution)
    )
    grid_pred = np.asarray(model.predict(np.c_[xx.ravel(), yy.ravel()])).reshape(xx.shape)

    ax.contourf(
        xx, yy, grid_pred, levels=[-0.5, 0.5, 1.5], cmap=ListedColormap(CLASS_COLORS), alpha=0.18
    )
    ax.contour(xx, yy, grid_pred, levels=[0.5], colors="0.3", linewidths=1)

    for label, (color, marker) in enumerate(zip(CLASS_COLORS, CLASS_MARKERS, strict=True)):
        mask = y == label
        ax.scatter(
            X[mask, 0],
            X[mask, 1],
            c=color,
            marker=marker,
            edgecolors="white",
            linewidths=0.6,
            s=50,
            label=f"class {label}",
        )

    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min, y_max)
    ax.set_xlabel(feature_names[0])
    ax.set_ylabel(feature_names[1])
    ax.legend(loc="best", frameon=False)
    if title:
        ax.set_title(title)
    return ax


def plot_training_errors(
    errors: Sequence[int],
    ax: Axes | None = None,
    title: str | None = "Misclassifications per epoch",
) -> Axes:
    """Plot the number of misclassified samples per training epoch."""
    if ax is None:
        _, ax = plt.subplots(figsize=(5, 3.5))
    epochs = np.arange(1, len(errors) + 1)
    ax.plot(epochs, errors, marker="o", markersize=3, color=CLASS_COLORS[0])
    ax.set_xlabel("Epoch")
    ax.set_ylabel("Misclassifications")
    ax.set_ylim(bottom=0)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax.grid(alpha=0.3)
    if title:
        ax.set_title(title)
    return ax
