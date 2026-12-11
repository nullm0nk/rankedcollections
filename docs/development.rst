.. Modified for Ranked Collections.

Development
===========

From the project root, use an isolated virtual environment and run::

    python -m pip install -e '.[dev]'
    python -m pytest tests src/rankedcollections docs README.rst
    python -m pytest --doctest-modules tests/benchmark_splits_fill.py
    python -m ruff check src tests
    python -m ruff format --check src tests
    python tools/check_types.py
    python -m sphinx -W -b html docs docs/_build/html
    python -m build
    python -m twine check dist/*

Run typing checks again from a clean environment with only the wheel and
mypy installed. Benchmark scripts under ``tests`` are optional. Some
historical comparison providers require their own dependencies or older
interpreters. Use ``benchmarks/compare.py`` for a reproducible comparison
with the exact upstream snapshot on the same interpreter.

See ``SECURITY.md`` for private reporting. Review upstream change history and
advisories before each release and once per quarter afterward.
