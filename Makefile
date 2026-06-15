# The analyser-family cookbook is rendered LOCALLY (the recipes execute the real
# analyser stack), then only the built site is published — CI never installs the
# heavy stack. See about/reproducibility.qmd.

.PHONY: setup preview render publish clean

# One-time: create the pinned render environment.
setup:
	uv sync

# Live preview while writing.
preview:
	uv run quarto preview

# Render the whole book, executing every recipe. Fails if any recipe errors —
# this is the "can't rot" gate.
render:
	uv run quarto render

# Publish: render first (the gate), then push the already-built _site to
# gh-pages. If `render` fails, nothing is published.
publish: render
	uv run quarto publish gh-pages --no-render --no-prompt

clean:
	rm -rf _site .quarto
