# Deep Learning Algorithms

**English** · [Português](README.pt-BR.md)

[![CI](https://github.com/cantoniazzi/deep-learning-algorithms/actions/workflows/ci.yml/badge.svg)](https://github.com/cantoniazzi/deep-learning-algorithms/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

Classic deep learning algorithms implemented **from scratch** with NumPy and explored through
Jupyter notebooks — from the single perceptron to modern architectures.

Each notebook pairs the intuition and the math behind an algorithm with a clean, tested
implementation and hands-on experiments. When it helps, results are compared against a
reference library (scikit-learn, PyTorch).

## Notebooks

| #  | Topic | Key ideas | Status |
|----|-------|-----------|--------|
| 01 | [Perceptron](notebooks/01_perceptron.ipynb) | Linear threshold unit, perceptron learning rule, linear separability, the XOR problem | ✅ |
| 02 | Adaline & gradient descent | Continuous loss, MSE, batch vs. stochastic gradient descent | 🔜 |

See the full [roadmap](docs/en/roadmap.md).

## Repository structure

```
.
├── notebooks/        # One notebook per algorithm (theory → implementation → experiments)
├── src/dlab/         # Reusable from-scratch implementations, imported by the notebooks
│   ├── models/       #   Algorithms (e.g. Perceptron)
│   ├── datasets.py   #   Small toy datasets (logic gates, separable data…)
│   └── plotting.py   #   Decision boundaries, training curves
├── tests/            # Unit tests for everything in src/
└── docs/             # Roadmap, notebook guide and math notation (en / pt-br)
```

**Design principle:** notebooks tell the story; `src/dlab` holds the code. Any implementation
that a notebook relies on lives in the package and is covered by tests, so notebooks stay
readable and the code stays correct.

## Getting started

You can run the project locally with Python or in a container with Docker.

### Option A — local Python

Requirements: Python 3.10+.

```bash
git clone https://github.com/cantoniazzi/deep-learning-algorithms.git && cd deep-learning-algorithms
make install   # creates .venv and installs the project + dev tools
make lab       # opens JupyterLab
```

Without `make`:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
jupyter lab
```

### Option B — Docker

Requirements: Docker with Compose v2. No local Python needed.

```bash
make docker-lab     # builds the image and starts JupyterLab at http://localhost:8888
make docker-check   # runs lint, tests and notebooks inside the container
make docker-shell   # opens a shell inside the container
```

Without `make`: `docker compose up lab`.

The repository is mounted into the container, so edits to notebooks and `src/` are reflected
immediately — rebuild (`make docker-build`) only when dependencies in `pyproject.toml` change.
JupyterLab listens on `localhost` only and has no token by default. Optional environment
variables:

| Variable | Default | Purpose |
|----------|---------|---------|
| `JUPYTER_PORT` | `8888` | Host port for JupyterLab |
| `JUPYTER_TOKEN` | *(empty)* | Require this token to log in |

## Development

```bash
make test            # unit tests
make test-notebooks  # executes every notebook top-to-bottom
make lint            # ruff (code + notebooks)
make format          # auto-format
make check           # everything CI runs
```

Conventions for writing new notebooks are in the [notebook guide](docs/en/notebook-guide.md),
and the shared math notation is in [notation](docs/en/notation.md).

## Documentation

| | English | Português |
|---|---|---|
| Roadmap | [docs/en/roadmap.md](docs/en/roadmap.md) | [docs/pt-br/roadmap.md](docs/pt-br/roadmap.md) |
| Notebook guide | [docs/en/notebook-guide.md](docs/en/notebook-guide.md) | [docs/pt-br/notebook-guide.md](docs/pt-br/notebook-guide.md) |
| Notation | [docs/en/notation.md](docs/en/notation.md) | [docs/pt-br/notation.md](docs/pt-br/notation.md) |

## Contributing

This is primarily a personal study repository, but issues pointing out mistakes or suggesting
improvements are very welcome.

## License

[MIT](LICENSE)
