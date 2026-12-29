# Verification — Snake-in-the-Box

Run from a clean checkout with Python 3.11+:

```bash
python -m pip install -e ".[dev]"
MPLBACKEND=Agg python -m pytest -q
MPLBACKEND=Agg python -m docs.reproduce
```

CI in `.github/workflows/ci.yml` installs the package with dev dependencies,
runs the pytest suite, and verifies documentation evidence with
`python -m docs.reproduce`.

| Surface | Verified by |
| --- | --- |
| Tests | `MPLBACKEND=Agg python -m pytest -q` |
| Documentation evidence | `MPLBACKEND=Agg python -m docs.reproduce` |
| Manuscript | `docs/manuscript/config.yaml` lists the six sections (all placeholder-free) |
| Versioning | `2026.12.29` across `pyproject.toml`, `CITATION.cff`, and `CHANGELOG.md` |
