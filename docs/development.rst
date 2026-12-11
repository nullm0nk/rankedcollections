.. Modified for Ranked Collections.

Development
===========

From the project root, use an isolated virtual environment and run::

    python -m pip install -e '.[dev]'
    python -m pytest tests src/rankedcollections docs README.md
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

Publishing a release
--------------------

GitHub Actions runs integration checks on branch pushes and pull requests.
The checks cover CPython 3.11–3.15 on Linux and a Windows smoke test.
The release workflow runs those same checks when a version tag such as
``v0.1.0`` is pushed. It requires the tagged commit to be on ``main`` and
the tag to match the package version. It passes the checked wheel and sdist
to the publishing job, which uses the ``pypi`` environment.

Configure a PyPI Trusted Publisher for the repository with workflow
``release.yml`` and environment ``pypi``. For a first release, use a pending
publisher. Add a tag rule for ``v*`` to the GitHub environment. The publish
job authenticates through GitHub OIDC.

After the workflow and release commit are on GitHub and their branch
checks pass, an authorized version-tag push starts publication. Review
the result in the release workflow run and verify the files on PyPI.
