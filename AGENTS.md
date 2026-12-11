# AGENTS.md — Ranked Collections

## Project contract

Ranked Collections is an independent, Apache-2.0 derivative of Grant Jenks's
Sorted Containers. Build a small, dependable, pure-Python library of sorted
collections for a solo maintainer. The working distribution and import name
is `rankedcollections`. Target CPython 3.11–3.15 for the initial release;
maintain a zero-runtime-dependency, platform-independent wheel. Do not claim
support for interpreters or platforms without evidence.

- `prompt.md` is the initial implementation task, including the rename map,
  feature specification and release-candidate acceptance criteria. Execute it
  when explicitly requested, not on every unrelated task.
- `context.md` records project history, decisions and handoff state. Consult it
  for major changes, naming, provenance, roadmap or session handoffs. Update
  its status section after material work; do not duplicate this file there.
- Inspect the actual tree and its configuration before relying on paths or
  commands below. The upstream checkout may not be identical to its PyPI release.

## Non-negotiable invariants

- Preserve sorted order, duplicate semantics, key-function behavior, index and
  slice semantics, set membership, mapping/view behavior, copy and new-namespace
  pickle round trips. Preserve documented behavior except explicitly approved
  changes. Do not promise thread safety or old-namespace pickle compatibility.
- Reuse existing bisect operations and block/index structures. Prefer small,
  independently testable additions over algorithm rewrites. Do not silently
  degrade asymptotic or observed performance; never invent benchmark results.
- Runtime code uses the standard library only. Add development-only tools when
  justified; seek approval before adding runtime dependencies, native code,
  network behavior, telemetry, or a new major abstraction.
- Keep public interfaces small, typed and documented. Types must describe actual
  runtime behavior, including dynamic forwarding, keyed construction and views.
  Do not hide gaps with blanket `Any`, ignores or misleading type annotations.
- Keep the independent namespace and branding consistent. Do not provide an
  upstream-name import shim, replace someone else's registry listing, or confuse
  users about who maintains this distribution. Conventional Python vocabulary
  such as `sorted`, `bisect`, `key`, `list`, and `dict` is not legacy branding.

## Licensing and provenance — release blockers

Apache-2.0 section 4 governs redistribution. Preserve all relevant upstream
copyright, attribution, patent and trademark notices; preserve applicable
NOTICE contents and other component licenses. Include the complete unmodified
Apache-2.0 license text, not just an SPDX identifier or a link to it.

- Maintain `UPSTREAM.md` with the original repository URL, exact source commit
  (or explicitly unknown), source version, original credit and modifications.
  Keep the original upstream license/header text if it contains attribution.
- Every modified inherited file must carry a prominent modification notice in
  a format that is valid for that file. A central log alone does not replace
  these notices. Preserve original notices even when renaming files. For
  formats that cannot carry a notice safely, identify the compliance issue and
  block release pending a compliant resolution; do not silently omit it.
- Never replace inherited copyright with the current maintainer's copyright or
  claim original authorship. Add new copyright only for actual new rights and
  only using an owner-supplied identity. Do not invent names, dates, email
  addresses, GitHub URLs or affiliations.
- Old names and URLs are allowed where needed for legal notices, attribution,
  provenance, archived upstream history, migration guidance or labeled
  comparative tests. Do not erase those records to satisfy a branding search.
- Check the wheel and sdist themselves for license and NOTICE files, not just
  the working tree. Stop any release if licensing is uncertain.

## Development and validation

Work from the project root, in an isolated virtual environment. Use the current
`pyproject.toml`, test configuration and actual available interpreters. After
initial modernization, the expected local workflow is:

```sh
python -m pip install -e '.[dev]'
python -m pytest
python -m ruff check src tests
python -m ruff format --check src tests
python -m mypy tests/typing/positive.py
python -m build
python -m twine check dist/*
```

Adjust the command list when the tool configuration changes; make the same
checks reproducible in CI. Use pytest for regressions, Hypothesis for bounded
property/stateful tests, mypy for consumer types, and Sphinx for inherited
reStructuredText docs when relevant. Test against the installed wheel for
packaging and type-distribution changes. Keep benchmarks separate from normal
unit tests; compare with the unchanged upstream baseline on the same runtime
and machine. Do not remove tests, weaken assertions or blanket-skip failures to
obtain green checks. Document legitimate name/API expectation changes.

For substantial work, briefly plan the milestones, run a baseline, make small
changes, verify each milestone, and report actual commands/results and gaps.
For small changes, read only relevant files and use proportionate tests.

## External actions and review

Local implementation, tests and builds are allowed when the task authorizes
changes. After verifying a change, create a local commit with a descriptive
message unless the user explicitly asks to leave it uncommitted. Stage only
changes relevant to the task. Routine local commits need no separate approval.

Do not delete or recreate `.git`, tag, push, create remotes, write to
registries, deploy docs, use credentials or publish without separate explicit
user authorization. Never run inherited upload/release jobs while porting
the repository. Avoid destructive cleanup and unrelated changes.

Before completion, review for broken ordering/index invariants, inaccurate type
signatures, old operational identifiers, license loss, artifact metadata, and
performance regressions. Report unresolved blockers honestly; a local build
is not a published release or proof of full platform support.
