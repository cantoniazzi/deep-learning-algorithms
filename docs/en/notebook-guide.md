# Notebook guide

**English** · [Português](../pt-br/notebook-guide.md)

Conventions that keep every notebook consistent and easy to follow.

## File naming

`notebooks/NN_snake_case_topic.ipynb` — two-digit prefix following the [roadmap](roadmap.md)
order, e.g. `01_perceptron.ipynb`, `04_mlp_backpropagation.ipynb`.

## Standard structure

Every notebook follows the same outline, so readers always know where to look:

1. **Title & overview** — what the algorithm is, learning objectives, prerequisites
   (links to earlier notebooks).
2. **Intuition** — the idea in plain language, plus a little historical context.
3. **Mathematical formulation** — model, loss / learning rule, key results. Use the shared
   [notation](notation.md).
4. **Implementation** — the core of the algorithm, explained step by step. The full,
   tested implementation lives in `src/dlab/` and is imported here.
5. **Experiments** — start with toy data where behavior is easy to see, then move to a real
   dataset. Each experiment answers a question stated in a markdown cell before it.
6. **Comparison with a reference library** — scikit-learn or PyTorch, when one exists.
7. **Takeaways & limitations** — what worked, what didn't, and what motivates the next notebook.
8. **References** — papers and books.

## Code vs. narrative

- Logic that is reused, or that deserves tests, goes in `src/dlab/` — not in notebook cells.
- Notebook cells should be short: setup, a call, a plot, an observation.
- Small illustrative snippets (e.g. one update step done by hand) are fine inline.

## Reproducibility

- Define a single `SEED` at the top and pass `random_state=SEED` everywhere.
- Notebooks must run top-to-bottom on a clean kernel (`make test-notebooks` checks this in CI).
- Keep runtime short (≲ 1 min on CPU). Use subsets of large datasets.
- Do not commit datasets. Use bundled datasets (scikit-learn), generate data, or download
  into the git-ignored `data/` folder.

## Outputs

Notebooks are committed **with outputs** so that plots render on GitHub. Before committing,
restart the kernel and run all cells so execution counts are sequential.

## Language

Notebooks, code and docstrings are written in English. Project documentation lives in both
`docs/en/` and `docs/pt-br/` and must be kept in sync.
