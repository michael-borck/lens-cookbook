# lens-cookbook

End-to-end, **executable** recipes for the [lens analyser family](https://michael-borck.github.io/lens-analysers/)
— the small, composable tools that turn a file into structured JSON signals, plus
the lenses and benchmark built on them.

Each recipe is a Quarto document whose code actually ran against the shared mock
cohorts in [`cohorts/`](cohorts/README.md); the output you see is the real result.
The family **describes how work was made and never grades it** — signals are
evidence for a human to weigh.

> **Rendered book: <https://michael-borck.github.io/lens-cookbook/>** (republish with `make publish`).

## What's inside

- **`recipes/`** — one task per file (read a document, read code, find the
  submission that stands apart, map signals to a rubric with assessment-lens).
- **`cohorts/`** — small, deliberately varied mock submissions (essays, code) the
  recipes run against. Fictional teaching fixtures, not real student work.
- **`about/reproducibility.qmd`** — what's deterministic, what wobbles, and why
  that's fine.

## Running it

```bash
make setup      # create the pinned render environment (uv)
make preview    # live preview while editing
make render     # execute every recipe and build the book
make publish    # render (the gate), then publish the built site to gh-pages
```

Recipes pin the exact PyPI versions they were rendered against (see
`pyproject.toml`), so the committed outputs match what you install. The book is
rendered locally because the recipes execute the real analyser stack; CI never
needs to install it.

## The contract these recipes rely on

Every analyser is called the same way:

```python
from name_analyser import analyse
result = analyse("some/file")     # or NameAnalyser().analyse(...)
```

See the family [conventions](https://michael-borck.github.io/lens-analysers/CONVENTIONS.html).
