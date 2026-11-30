# jaycewalzer.com

[![check](https://github.com/jaycewalzer1/jaycewalzer-site/actions/workflows/check.yml/badge.svg)](https://github.com/jaycewalzer1/jaycewalzer-site/actions/workflows/check.yml)

My portfolio site, live at [jaycewalzer.com](https://jaycewalzer.com). It is plain static files served by GitHub Pages from `main` (no Jekyll, no framework).

## How it's made

`index.html` is generated, not hand-edited:

```
python3 tools/build.py
```

| Source | What it holds |
|---|---|
| `site.json` | intro, photos, jobs, and the project list with order and featured flags |
| `assets/content/<slug>.md` | each project's write-up: paragraphs, then optional `stack:` and `links:` lines |
| `assets/video/<slug>-demo.mp4`, `<slug>-explainer.mp4` | demo and explainer videos, picked up when present (durations read with `ffprobe`) |
| `tools/template.html` | the page shell |

## Other pieces

- `explainers/` — the scripts that render each project's explainer video (Manim and friends), with shared styling in `style.py`.
- `tools/wash.py` — washes raw photos into the site's faded, cool-shadow look: `uv run --with pillow --with numpy tools/wash.py assets/raw assets/washed`.
- `tools/sync/` — a weekly launchd job that checks the Overleaf resume and my GitHub repos for changes and, if anything moved, runs a headless Claude Code pass to update the site. See [`tools/sync/README.md`](tools/sync/README.md).
- `tools/check.py` — fails if `index.html` links to a local file that isn't in the repo.

## Checks

On every push, CI rebuilds `index.html` and fails if it differs from the committed one, then checks every local link.

## License

The code (`tools/`, `explainers/`, the page template) is [MIT](LICENSE). The photos, resume, videos and write-ups are not covered by it; photos credited on the page keep their own Creative Commons licenses.
