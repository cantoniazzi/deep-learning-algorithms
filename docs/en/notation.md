# Notation

**English** · [Português](../pt-br/notation.md)

Symbols used consistently across all notebooks. Notebooks introduce extra symbols locally
when needed.

## Data

| Symbol | Meaning |
|--------|---------|
| $n$ | number of samples |
| $d$ | number of input features |
| $\mathbf{x} \in \mathbb{R}^d$ | one input sample (column vector) |
| $\mathbf{x}^{(i)}$ | the $i$-th sample of the dataset |
| $X \in \mathbb{R}^{n \times d}$ | design matrix, one sample per row (`X` in code) |
| $y,\ y^{(i)}$ | true target / label |
| $\hat{y}$ | model prediction |

## Model

| Symbol | Meaning |
|--------|---------|
| $\mathbf{w} \in \mathbb{R}^d$ | weight vector (`weights_`) |
| $b$ | bias (`bias_`) |
| $z = \mathbf{w}^\top \mathbf{x} + b$ | net input / pre-activation |
| $\phi(\cdot)$ | activation function |
| $W^{[l]},\ \mathbf{b}^{[l]}$ | weights and biases of layer $l$ (multilayer networks) |
| $\mathbf{a}^{[l]}$ | activations of layer $l$ |

## Training

| Symbol | Meaning |
|--------|---------|
| $\eta$ | learning rate (`learning_rate`) |
| $\mathcal{L}$ | loss for one sample |
| $J$ | cost: loss averaged over the dataset |
| $\nabla_{\mathbf{w}} J$ | gradient of the cost w.r.t. the weights |
| epoch | one full pass over the training set |

## Conventions

- Vectors are bold lowercase ($\mathbf{x}$), matrices uppercase ($X$, $W$), scalars italic ($b$, $\eta$).
- Binary labels are $\{0, 1\}$ unless a notebook states otherwise.
- Trailing underscore in code (`weights_`, `errors_`) marks attributes learned during `fit`,
  following the scikit-learn convention.
