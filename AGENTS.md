# AGENTS.md

Guidelines for AI coding agents (Claude Code, Codex, Copilot, Cursor, etc.) working in this
repository. Humans are welcome to read it too.

## Project purpose

A study repository: classic deep learning algorithms implemented **from scratch** (NumPy) and
explored through Jupyter notebooks, following the order in `docs/en/roadmap.md`. The goal is
**understanding**, not performance — clarity beats cleverness.

## Layout

```
notebooks/NN_topic.ipynb   # narrative: intuition, math, experiments (one per algorithm)
src/dlab/models/           # from-scratch implementations (one module per algorithm)
src/dlab/datasets.py       # toy datasets shared by notebooks
src/dlab/plotting.py       # shared plotting helpers
tests/                     # pytest, mirrors src/dlab
docs/en/, docs/pt-br/      # roadmap, notebook guide, notation (always kept in sync)
```

## Commands

Use the project virtualenv (`.venv`). Create it with `make install` if missing.

| Task | Command |
|------|---------|
| Unit tests | `make test` |
| Run all notebooks | `make test-notebooks` |
| Lint / format check | `make lint` |
| Auto-format | `make format` |
| Everything CI runs | `make check` |
| Execute one notebook in place | `.venv/bin/jupyter nbconvert --to notebook --execute --inplace notebooks/<file>.ipynb` |
| Everything CI runs, in Docker | `make docker-check` |

Run `make check` before declaring a task done.

### Docker

`Dockerfile` + `compose.yaml` provide the same environment in a container (`make docker-lab`,
`make docker-check`, `make docker-shell`). The repo is bind-mounted at `/workspace` and the
image sets `VENV=/opt/venv`, so every `make` target works unchanged inside the container.
When adding a dependency to `pyproject.toml`, make sure `make docker-check` still passes
(it rebuilds the image).

## Rules

### Implementations (`src/dlab/`)
- **NumPy only** for from-scratch models. scikit-learn / PyTorch may be used in notebooks for
  comparison, never inside a from-scratch implementation.
- Follow the scikit-learn style API: hyperparameters in `__init__`, `fit(X, y)` returns `self`,
  `predict`, `score`; learned attributes end with `_` (`weights_`, `errors_`).
- NumPy-style docstrings that state shapes, e.g. `X : ndarray of shape (n_samples, n_features)`.
- Type hints on public functions. Validate inputs and raise `ValueError` with a clear message.
- Every model gets tests in `tests/test_<module>.py`: learns what it should, fails where theory
  says it must (e.g. perceptron on XOR), reproducible with a seed, rejects invalid input.
- Follow the symbols in `docs/en/notation.md` for variable names where reasonable.

### Notebooks (`notebooks/`)
- Follow the structure in `docs/en/notebook-guide.md` (overview → intuition → math →
  implementation → experiments → comparison → takeaways → references).
- Keep logic in `src/dlab/`; notebooks import it. Only short illustrative snippets inline.
- A single `SEED` constant at the top; pass it as `random_state` everywhere.
- Must run top-to-bottom on a clean kernel in under ~1 minute on CPU.
- Commit **with outputs**: re-execute the whole notebook after any change.
- Never state a number in markdown that the code did not produce — re-read the outputs after
  executing and make sure the narrative matches them.
- Edit `.ipynb` files with notebook-aware tools (or `nbformat`), never with raw text
  replacement on the JSON.

### Documentation
- Notebooks, code, docstrings and commit messages: **English**.
- Docs exist in **English and Brazilian Portuguese**. Any change to `README.md` or `docs/en/`
  must be mirrored in `README.pt-BR.md` / `docs/pt-br/` in the same change.
- When a notebook is added or its status changes, update: the roadmap (both languages) and the
  notebooks table in both READMEs.

### Dependencies & data
- Do not add dependencies unless clearly necessary; add them to `pyproject.toml` with a lower
  bound. Heavy optional stacks (e.g. PyTorch) go in an optional extra.
- Never commit datasets or model weights. Use bundled/generated data or the git-ignored `data/`.

### Git
- `main` is protected: direct pushes are blocked and every change goes through a pull request
  that must pass CI. Work on a branch named after the change type (`feat/adaline`,
  `fix/perceptron-bias`, `docs/roadmap`).
- Conventional, imperative commit messages in English (`feat: add adaline notebook`,
  `fix: correct perceptron bias update`).
- Fill in `.github/pull_request_template.md` when opening a PR.
- Do not commit or push unless asked.
