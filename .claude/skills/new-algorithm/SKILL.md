---
name: new-algorithm
description: Scaffold a new algorithm in this repository — from-scratch implementation in src/dlab, tests, a notebook following the standard structure, and bilingual doc updates. Use when the user wants to start the next roadmap item or study a new deep learning algorithm.
---

# New algorithm

Adds one algorithm end to end, following `AGENTS.md` and `docs/en/notebook-guide.md`.

## Steps

1. **Pick the slot.** Read `docs/en/roadmap.md`. Use the roadmap number and a snake_case slug
   (e.g. `02_adaline`). If the algorithm is not on the roadmap, propose where it fits and
   confirm with the user.

2. **Implementation** — `src/dlab/models/<slug_without_number>.py`
   - NumPy only, scikit-learn style API (`__init__` hyperparameters, `fit` → `self`, `predict`,
     `score`, learned attributes ending in `_`).
   - NumPy-style docstring with the update rule / loss written out.
   - Export it in `src/dlab/models/__init__.py`.
   - Use `src/dlab/models/perceptron.py` as the reference for style.

3. **Tests** — `tests/test_<module>.py`
   - Learns a problem it should solve; fails (or behaves as theory predicts) where it should;
     reproducible with a fixed seed; invalid input raises `ValueError`.
   - Add any new shared dataset to `src/dlab/datasets.py` (with tests) and any reusable plot
     to `src/dlab/plotting.py`.

4. **Notebook** — `notebooks/NN_slug.ipynb`
   - Sections: Overview (objectives, prerequisites) → Intuition → Mathematical formulation →
     Implementation → Experiments (toy data first, then real data) → Comparison with a
     reference library → Takeaways & limitations → References.
   - `SEED` constant at the top. Keep runtime under ~1 minute.
   - Use `notebooks/01_perceptron.ipynb` as the reference for tone and depth.
   - Execute it in place and read the outputs; make every claim in markdown match them.

5. **Docs (both languages)**
   - `docs/en/roadmap.md` and `docs/pt-br/roadmap.md`: update status.
   - `README.md` and `README.pt-BR.md`: add/update the row in the notebooks table.
   - New symbols that will be reused → `docs/en/notation.md` and `docs/pt-br/notation.md`.

6. **Verify** — run `make check`. Report results honestly, including failures.
