# Changelog

All notable changes to this project are documented here. The format is loosely
based on [Keep a Changelog](https://keepachangelog.com/), and the project aims
to follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Fixed
- Dockerfile apt installs retry with HTTP pipelining disabled to survive
  transient `deb.debian.org`/Fastly "File has unexpected size" mirror syncs.

## [0.0.2] - 2026-07-23

New Harbor/Skaha image tag: `images.canfar.net/private-test/verbinal-execution:0.0.2`.

### Added
- Baked JAX astronomy + SED stack: `jax`/`jaxlib` 0.10.2 (CPU), `optax`,
  `starred-astro`, `bagpipes`, and `nautilus-sampler` (see `requirements.txt`).
  The bagpipes IGM grid (`d_igm_grid_inoue14.fits`) is pre-generated at build
  time so first import works for non-root Skaha uids.
- User-site installs: `sitecustomize.py` enables `site.ENABLE_USER_SITE` for the
  image venv; `startup.sh` sets `PYTHONUSERBASE=$HOME/.local` so
  `python3 -m pip install --user <pkg>` is importable by `run_code`.
- Import smokes for JAX devices/compute and user-site enablement.

### Changed
- Default `mem_fraction` / `VERBINAL_MEM_PERCENT` is **0** (no `ulimit -v`).
  JAX/XLA reserves large virtual address space that is not RSS; the previous
  75% VAS cap aborted `jax.devices()`. Opt back in via config if needed.
  Watcher version → `1.1.0`.
- Bumped science-stack floors: `scipy>=1.17.1`, `reproject>=0.19.0`,
  `regions>=0.11`, `fitsio>=1.3.0`, `scikit-learn>=1.9.0`,
  `scikit-image>=0.26.0`.
- CI Actions: `actions/checkout@v7`, `actions/setup-python@v6`,
  `docker/setup-buildx-action@v4`, `docker/build-push-action@v7`.
- Image size guidance ~1.7 GB (BAGPIPES model grids + jaxlib dominate the bump).

### Prior unreleased (landed in 0.0.2 tree)
- Linting and formatting: Ruff, ShellCheck, Hadolint, actionlint; CI `lint` job;
  `.pre-commit-config.yaml`, `.editorconfig`.
- Open-source scaffolding: `CODE_OF_CONDUCT.md`, issue/PR templates, Dependabot.

## [0.0.1] - 2026-06-02

Initial release.

### Added
- Long-lived file-drop watcher (`opt/verbinal/watcher.sh`) as the contributed-
  session entrypoint: polls `inbox/`, runs python/bash snippets, writes JSON
  results to `out/`, archives requests to `done/`.
- Skaha contributed-session contract: `/skaha/startup.sh` launches a `:5000`
  liveness web surface alongside the watcher, with the
  `ca.nrc.cadc.skaha.type="contributed"` label.
- Request claiming designed for cavern's single-`PUT` model (no rename):
  claim-on-complete-parse with a byte-stability grace window for malformed files.
- Result encodings: `utf8` by default, `base64` for non-UTF-8 output, so result
  files are always valid JSON.
- `status.json` as a live activity record (`state`, `current`, `last_request`,
  `processed_count`, `last_error`, `resolved_home`/`resolved_user`); single
  writer keeps the heartbeat fresh even during long requests.
- `:5000` health endpoint reports live state plus capability discovery
  (`python_version`, `package_count`, `packages`).
- Optional `verbinal-execution` config key (relocate `exec_dir`, tune
  poll/cap/timeout/memory); runs entirely on defaults with no config file.
- Lean image: `python:3.11-slim` base + the star-ai-images science stack
  installed into a venv via a multi-stage build (~1 GB; `jupyter` omitted).
- Test suites: `checklist.sh` (37), `integration.sh` (14), `imports.sh` (19),
  and a GitHub Actions workflow that builds the image and runs all three.

[Unreleased]: https://github.com/szautkin/verbinal-execution/compare/0.0.2...HEAD
[0.0.2]: https://github.com/szautkin/verbinal-execution/compare/0.0.1...0.0.2
[0.0.1]: https://github.com/szautkin/verbinal-execution/releases/tag/0.0.1
