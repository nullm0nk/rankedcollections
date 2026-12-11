# Project context and handoff — Ranked Collections

Last updated: 2026-12-11 (Ranked Collections 0.1.0 local release candidate).

This file is a portable memory of the discussion with ChatGPT. It is meant to
be uploaded or pasted into future chats, and kept at the repository root so
Codex can update its handoff state. It is not a substitute for inspecting the
actual source tree. `AGENTS.md` owns durable agent rules; `prompt.md` owns the
initial implementation scope. If this file is stale, reconcile it with the
latest owner instructions and actual repository evidence.

## 1. Owner's larger objective

The owner wants to create an independently branded portfolio of developer
libraries for PyPI and npm by legally adapting existing popular open-source
GitHub projects. The priorities are:

- High existing upstream adoption (a demand signal, not inherited users).
- Permissive licenses: especially MIT, ISC, BSD-2-Clause, BSD-3-Clause and
  Apache-2.0; no unlicensed or restricted source-available projects.
- Real functionality, independent identity, meaningful improvements and
  a sustainable release process, rather than mass-publishing identical copies.
- Solo maintainability: small, mature codebases, few or zero runtime
  dependencies, no native extensions, minimal external service coupling.
- Prefer deterministic in-memory utilities; avoid security-critical software,
  network protocols, cryptography, authentication, untrusted file parsers,
  heavyweight frameworks and constantly changing external integrations.
- Independent GitHub repository and independently named registry distribution.
  Future monetization might include support, sponsorship, consulting or
  premium extensions, but no business model has been selected.

The owner specifically selected `sortedcontainers` as the first project, plans
to clone the repository and remove `.git`, and requested these three Markdown
files to hand off implementation to Codex. The owner wants a comprehensive
rename, not merely a different distribution name.

## 2. Legal and distribution decisions from the earlier discussion

An open-source license grants redistribution/modification rights; it does not
transfer copyright or permit pretending to be the original author. A new fork
can have its own name, releases, maintainers, roadmap and commercial activity,
while preserving applicable original copyright, attribution and license text.
MIT, ISC and BSD have relatively simple notice requirements. Apache-2.0 adds
express patent provisions and specific redistribution duties, including
prominent notices in modified files and preserving relevant NOTICE contents.
Copyleft licenses can also permit forks but may constrain distribution or
network-use terms. A public repository without a license does not imply
permission to republish independently.

For this project keep Apache-2.0, preserve relevant original notices, include
its full official text, preserve upstream provenance, mark modified inherited
files and audit the actual wheel/sdist. Do not pass the original project off as
our own authorship. Rebrand operational surfaces, while retaining upstream
names and links in legal attribution, migration and historical records. Respect
trademark rights and avoid confusion or implied endorsement. Owner identity,
contact information, and future GitHub account are not yet provided.

PyPI and npm permit legitimate licensed derivatives in principle, subject to
registry rules against infringement, impersonation and misleading names.
A new name starts with no inherited download counts, dependents, stars or
reputation. Download counts include transitive installs and CI activity and
are not unique users. Registry name availability is not trademark clearance.
PEP 541 is a separate possible path for qualifying abandoned PyPI projects;
no transfer or claim of abandonment is planned for this project. The public
repository shows activity after the last PyPI release. For npm, a future
branded scope may help group related utilities.

These notes are general licensing research, not an individualized legal opinion
or a completed audit. Obtain professional review for unresolved licensing or
trademark questions before publication.

## 3. Why `sortedcontainers` was chosen

Upstream: https://github.com/grantjenks/python-sortedcontainers
Registry: https://pypi.org/project/sortedcontainers/
Documentation: https://grantjenks.com/docs/sortedcontainers/
License: Apache-2.0. Original author: Grant Jenks.

At research time (2026-12-11), PyPI showed 2.4.0, released 2021-05-16. The
public master branch was more modern than that release; it already used a
`src/sortedcontainers/` layout, setuptools/`pyproject.toml`, Ruff, pytest/tox,
Sphinx docs, benchmark code and CI. Its package metadata still reported
version 2.4.0, with a `>=3.2` Python floor and older license metadata, while
its CI/tox configuration targeted newer Python versions. Public GitHub showed
roughly 4,000 stars. The earlier exploratory conversation reported roughly
257 million monthly downloads, but that historical estimate is not a fresh
verified metric or an adoption forecast; recheck before quoting publicly.

The library is pure Python and solves a stable problem: sorted mutable lists
(including keyed lists), sorted sets, sorted mappings and ordered views. It
has established performance-oriented block/index structures and tests. It
is attractive for low maintenance, but correctness and performance of index
updates, sorting keys, comparisons and container invariants are important.
A mature library still requires security monitoring and runtime compatibility
checks. No project is guaranteed to be maintenance-free.

Relevant upstream findings:
- Issue #246 requests container type annotations:
  https://github.com/grantjenks/python-sortedcontainers/issues/246
- Issue #244 requests a default sorted dictionary; #248 proposes merging
  list classes. Neither is in our initial scope; both would expand maintenance.
- Upstream master `LICENSE` displayed a short Apache-2.0 notice with copyright
  2014–2024 Grant Jenks. Audit the actual snapshot; preserve that notice and
  distribute the complete license text, not merely the short form.
- Upstream `tox.ini` contained a documentation upload environment using an
  original maintainer's destination. Do not execute it; remove upstream deploy
  wiring from the new project.
- The old public API includes `SortedList`, `SortedKeyList`, the legacy alias
  `SortedListWithKey`, `SortedDict`, `SortedSet`, `SortedKeysView`,
  `SortedItemsView`, and `SortedValuesView`.

## 4. Proposed first-release product decisions

The following choices were made by ChatGPT as a concrete starting point for
Codex, not as already approved or implemented product facts. The owner can
change them before executing the task.

| Item | Proposed choice |
| --- | --- |
| Display brand | Ranked Collections |
| Distribution/import/repo slug | `rankedcollections` |
| Version | `0.1.0` |
| License | Apache-2.0 |
| Python target | CPython 3.11–3.15; `requires-python >=3.11` |
| Runtime dependencies | None |
| Core types | `RankedList`, `RankedKeyList`, `RankedDict`, `RankedSet` |
| Mapping views | `RankedKeysView`, `RankedItemsView`, `RankedValuesView` |
| Deprecated alias | Remove `SortedListWithKey`; migrate to `RankedKeyList` |
| Compatibility | Preserve ordinary method names and behavior; new namespace only |
| Typing | Generic types, inline/stubs as appropriate, bundled `py.typed` |
| New functionality | `count_range`, `count_key_range` using existing bisect/index operations |
| Packaging | setuptools, modern SPDX metadata, wheel + sdist |
| Dev tooling | pytest, Hypothesis, Ruff, mypy, build, twine, existing Sphinx docs |
| CI | Supported CPython matrix, platform smoke checks, no publication |

The name is provisional. Exact-name web searches did not establish a verified
collision, but PyPI lookup endpoints were inaccessible during research. No
reservation or trademark clearance was performed. Check before publication;
if the name changes, update the task's rename map and all references together.
The owner has not supplied a preferred brand name, maintainer identity, GitHub
handle, support channel or publishing configuration.

Why this scope: generic typing is a concrete upstream user need. Counting a
range with existing boundary-index operations avoids materializing results
and is small enough to test thoroughly. Maintain upstream's architecture
rather than rewriting a proven library. Keep normal names like `add`, `count`,
`bisect_left`, `irange`, and Python's data-model methods. Rename all branded
modules/classes/files consistently. No drop-in old import shim; old pickles
refer to the old namespace and are not guaranteed to work. See `prompt.md`
for the exact feature contracts and verification requirements.

## 5. How to start and resume

Before deleting `.git` from the clone, capture the exact upstream commit:

```sh
git clone https://github.com/grantjenks/python-sortedcontainers.git rankedcollections
cd rankedcollections
git rev-parse HEAD > upstream-commit.txt
```

Keep a backup of the untouched clone or its exact commit reference. If `.git`
has already been removed and the SHA was not saved, do not guess it from the
version. Record the uncertainty and recover it before release. The owner can
remove `.git` themselves, then optionally initialize a fresh local repository
for tracking changes. Removing Git metadata does not remove license duties.
Copy `AGENTS.md`, `prompt.md` and `context.md` into the clone root. Launch Codex
from that directory (especially when there is no Git root). Start with:

> Read AGENTS.md, context.md and prompt.md. Execute the initial implementation
> task in prompt.md, including the complete rebrand and all specified local
> validation. Update context.md with observed results and follow AGENTS.md
> for local commits. Do not push, publish, deploy or erase upstream attribution.

`AGENTS.md` is auto-discovered by Codex; `prompt.md` and `context.md` are
ordinary Markdown files, referenced explicitly here. Restart the session
when editing AGENTS.md if needed so guidance is rediscovered.

For a new ChatGPT chat later, attach the latest `context.md` and say:

> Continue my independent open-source package project using this handoff.
> Treat pending work and unverified assumptions as pending, and help me decide
> the next step based on the current repository and actual test results.

Include the updated `AGENTS.md`, `prompt.md`, code or final Codex report when
asking for technical review. Do not assume the chat can see local files.

## 6. Initial shortlist for the wider portfolio (not selected yet)

Earlier research identified these other possible candidates. Licenses and
maintenance levels must be checked against the exact version before any fork.
The following are examples to revisit, not an instruction to clone them all.

| PyPI | General scope | npm | General scope |
| --- | --- | --- | --- |
| `tabulate` | Text/table formatting | `clsx` | Conditional class names |
| `inflection` | Naming/pluralization | `picocolors` | Terminal colors |
| `texttable` | ASCII tables | `yocto-queue` | FIFO queue |
| `natsort` | Natural sorting | `fast-deep-equal` | Deep equality |
| `humanize` | Human-readable values | `kleur` | Terminal colors |
| `more-itertools` | Iterator utilities | `dequal` | Deep equality |
| `cachetools` | Cache implementations | `pretty-bytes` | Byte formatting |
| `tenacity` | Retry logic | `slugify` | Slug generation |

More-itertools, cachetools and tenacity are potentially more demanding than
formatters. Avoid choosing a library solely for legacy downloads: for
example, `escape-string-regexp` now has competition from native
`RegExp.escape()`. Future forks should offer a real reason to adopt them.

Examples from the prior discussion: PIL → Pillow, fast-deep-equal →
react-fast-compare, and ansi-colors → kleur illustrate legitimate independent
forks or specialization. They are examples of the model, not assurances that
another fork will achieve comparable success.

## 7. Research sources (accessed 2026-12-11)

Codex guidance:
- Official AGENTS.md discovery and precedence:
  https://developers.openai.com/codex/guides/agents-md
- Official best practices (goal, context, constraints, done conditions):
  https://developers.openai.com/codex/learn/best-practices
- Recent guidance on concise, task-relevant persistent instructions:
  https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra
- Iterative work, task files, evidence and handoff conventions:
  https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex
- Long-horizon tasks and milestone validation:
  https://developers.openai.com/blog/run-long-horizon-tasks-with-codex

Licensing and registry policy:
- Apache-2.0 full text (especially sections 4 and 6):
  https://www.apache.org/licenses/LICENSE-2.0
- Open Source Initiative license information: https://opensource.org/licenses
- PyPI policies: https://policies.python.org/pypi.org/
- PEP 541 name transfer: https://peps.python.org/pep-0541/
- npm policies: https://docs.npmjs.com/policies/
- Canada Copyright Act, including moral rights (where applicable):
  https://laws-lois.justice.gc.ca/eng/acts/C-42/

Upstream and technical sources:
- https://github.com/grantjenks/python-sortedcontainers/blob/master/LICENSE
- https://github.com/grantjenks/python-sortedcontainers/blob/master/pyproject.toml
- https://github.com/grantjenks/python-sortedcontainers/blob/master/tox.ini
- https://github.com/grantjenks/python-sortedcontainers/blob/master/src/sortedcontainers/__init__.py
- https://github.com/grantjenks/python-sortedcontainers/issues
- Python support schedule: https://devguide.python.org/versions/
- Typing distribution spec: https://typing.python.org/en/latest/spec/distributing.html
- Stub guidance: https://typing.python.org/en/latest/guides/writing_stubs.html
- Packaging metadata: https://packaging.python.org/en/latest/guides/writing-pyproject-toml/
- PyPI Trusted Publishing: https://docs.pypi.org/trusted-publishers/
- Vulnerability monitoring: https://osv.dev/ and https://github.com/advisories
- Popularity research: https://pypistats.org/ and https://pepy.tech/

## 8. Local implementation handoff (2026-12-11)

- The destination began as an independent repository with an Apache license
  and task notes. Imported the clean reference from
  `/home/user/git/acme/reference/python-sortedcontainers`, upstream version
  2.4.0 and commit `3ac358631f58c1347f1d6d2d92784117db0f38ed`. The
  original reference checkout is intact. The verification snapshot is
  `/tmp/rankedcollections-preflight`.
- Runtime modules are `rankedlist.py`, `rankedset.py`, and `rankeddict.py`.
  Public exports are `RankedList`, `RankedKeyList`, `RankedSet`,
  `RankedDict`, `RankedKeysView`, `RankedItemsView`, and
  `RankedValuesView`. There is no upstream namespace shim or legacy
  `SortedListWithKey` alias. Existing pickle files reference the upstream
  namespace. See `docs/migration.rst`.
- Count methods use the existing bisections and rank index. Key-only
  forwarding follows keyed instance construction. The typing overlays
  represent guaranteed methods and document conservative treatment of
  dynamic constructors, ordering-key types and conditional methods. Runtime
  generic subscription uses the existing ABC and builtin bases.
- Preserved the original license notice byte-for-byte as `LICENSE.upstream`
  and verified `LICENSE` against the authoritative Apache text.
  No upstream NOTICE existed. Added a derivative NOTICE and provenance
  record, kept historical release content, and marked changed inherited
  files. Kept promotional, deployment and historical benchmark assets in
  the reference. The optional third-party Raymond Hettinger benchmark
  recipe stays there because the snapshot lacks its license notice. Old
  names in the port were reviewed and are used in credit, provenance,
  history, migration, the removed-alias regression and labeled comparisons.
- Name normalization leaves `rankedcollections` unchanged. PyPI JSON and
  Simple returned HTTP 404. The human project page returned an HTTP 200
  client challenge. Exact-name project and brand searches surfaced no
  confirmed collision. Availability and trademark clearance remain owner
  review items. Maintainer identity, support contact and publishing
  configuration remain unspecified.
- OSV returned empty results for the exact upstream commit and for both
  project/version pairs. The upstream GitHub advisory endpoint returned an
  empty list. `python -m pip_audit --local --progress-spinner off` found
  no known vulnerabilities for the installed packages it could audit,
  including upstream 2.4.0. It skipped the unpublished local distribution.
  Review advisories and changes before each release and quarterly afterward.

### Verification

The baseline command in the reference snapshot was
`PYTHONPATH=src /tmp/rankedcollections-venv/bin/python -m pytest --ignore=tests/sortedcollection.py`
(365 passed). The copied optional recipe's doctest also passed when run
separately with `PYTHONPATH=src /tmp/rankedcollections-venv/bin/python -m pytest -q --doctest-modules tests/sortedcollection.py`.

From the destination root, with `/tmp/rankedcollections-venv` activated:

```sh
python -m pip install -e '.[dev]'
python -m pytest -q tests src/rankedcollections docs README.rst
python -m pytest -q --doctest-modules tests/benchmark_splits_fill.py
python -m ruff check src tests tools benchmarks
python -m ruff format --check src tests tools benchmarks
python tools/check_types.py
python -m sphinx -W -q -b html docs /tmp/ranked-docs
python -m build --outdir dist/rc-mXoF9f
python -m twine check --strict dist/rc-mXoF9f/*
git diff --check
```

These checks passed locally. Pytest 9.2.0 and Hypothesis 6.173.0 collected
412 items plus the separately run inherited benchmark doctest on Linux
CPython 3.11.9, 3.12.16, 3.13.18, 3.14.10 and 3.15.2. Development checks on
3.13.18 used Ruff 0.17.7, mypy 2.4.1, Sphinx 9.2.0, build 1.6.1 and twine
7.0.0. The type runner verified the positive fixture, ten expected negative
diagnostics and four stub modules with a member-specific allowlist for
instance-bound methods. The GitHub workflow uses pinned action revisions
and a read-only test matrix. Hosted CI and Windows/macOS smoke checks have
yet to run.

Build made the wheel from the freshly built sdist. Both archives passed
strict Twine checks. The archive audit checked file names, embedded license
files byte-for-byte, license expression, `Requires-Python: >=3.11`, runtime
dependency metadata, stubs, `py.typed`, private-note exclusions and legacy
identifiers. The final paths and SHA-256 hashes are:

| Artifact | SHA-256 |
| --- | --- |
| `dist/rc-mXoF9f/rankedcollections-0.1.0-py3-none-any.whl` | `9bf6dc0ef1c70e8822555f7f06b5efc4bcd5b68a772ce66e60808343c3037387` |
| `dist/rc-mXoF9f/rankedcollections-0.1.0.tar.gz` | `b43f949cd0e12931595b7473a292fc1cca424c75d4af1fb2c7ea8f36ec323064` |

The inspection command was
`python /tmp/ranked-wheel-check/inspect_archives.py "$PWD" dist/rc-mXoF9f`.
Installed the final wheel, pytest and mypy in a fresh environment outside
the source tree. Verified distribution metadata, import path, seven
exports and absence of the upstream import. Ran
`python -m pytest -q -c /dev/null --doctest-glob='*.rst' "$root/tests/test_runtime_typing.py" "$root/README.rst"`
(8 passed) and `python "$root/tools/check_types.py"` there, with `root`
referring to this repository. Copy, deepcopy and pickle cases cover keyed
and unkeyed lists, sets and mappings. Then installed the exact reference
snapshot in that environment and verified independent import and metadata.

### Performance

Raw JSON measurements with medians are under `dist/benchmark-evidence`.
The script runs 72 fixed-seed workloads, each with seven samples, on two
sizes and keyed/unkeyed lists, sets and mappings. Both runs used Linux
CPython 3.13.18 on this machine. The second run reversed process order and
pinned both processes to CPU 1. To reproduce from the repository root:

```sh
PYTHONPATH=/tmp/rankedcollections-preflight/src python benchmarks/compare.py sortedcontainers
python benchmarks/compare.py rankedcollections
PYTHONPATH=/tmp/rankedcollections-preflight/src taskset -c 1 python benchmarks/compare.py paired-lookup
```

Several workloads exceeded the 10% review threshold in one pass. The
only same-case slowdown in both passes was 30,000-key unkeyed mapping
membership, with noisy samples. Both implementations inherit the same
`dict.__contains__`. The 50-sample follow-up alternated both mappings in
one process with identical probes and measured 2.458 ms upstream and
2.457 ms candidate per batch of ten passes. The initial slowdown did not
reproduce in that comparison. The candidate's second run measured a
median of 0.199 ms total for 100 counts over a 200,001-element interval,
and 708.3 ms total for 100 iterator counts over the same interval. These
are local measurements of those workloads.

### Owner checklist before any PyPI release

1. Review the code, original notices, archive hashes and remaining branding
   references. Confirm name and owner/support details. Keep the third-party
   recipe outside distribution unless its original terms have been verified.
2. Run hosted CI and review platform results before adding support claims.
   Repeat the archive and advisory checks if the candidate changes.
3. Decide on the actual repository and release workflow name. For the first
   PyPI release, set up a pending Trusted Publisher tied to that repository,
   workflow and a protected environment. Approve that publishing change
   separately and verify the release artifacts before authorizing an upload.
   See https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/.

The owner subsequently authorized a local release-candidate commit and made
local commits the default for verified changes. Tags, remote changes,
deployment, registry setup and publication require separate authorization.

### Trusted Publishing workflow

The owner completed the pending PyPI setup for `nullm0nk/rankedcollections`
with workflow `release.yml` and environment `pypi`. Added the local
tag-triggered workflow and enabled reuse of the existing integration matrix.
The release verifies tag/version equality and that the tag is on `main`.
The checked distributions pass from the build job to an isolated publish
job with GitHub OIDC permission. Ordinary pushes and pull requests run
the integration checks. The release workflow still needs its first hosted
run after the owner authorizes pushing the commit and release tag.

### Markdown README

`README.md` now serves GitHub and the PyPI package description. The current
doctest command ends with `README.md` in place of `README.rst`. The development
extra includes the Markdown renderer used by Twine. Verified 412 tests,
Sphinx with warnings treated as errors, actionlint, the Markdown renderer,
wheel description metadata, and both distribution archives with strict
Twine checks. The package still installs from the checkout while unpublished.
Branch pushes continue to run CI, including README doctests and package
validation. Publishing still requires a matching version tag.

### Hosted macOS runner removal

The first release run for the unpublished `v0.1.0` tag was blocked by GitHub
hosted macOS runner allocation, before any macOS test steps ran. At the
owner's request, removed the hosted macOS job from integration and release CI.
The Linux Python matrix, packaging checks, and Windows smoke job remain
release requirements. macOS verification remains pending. Existing tags
point to the workflow at their tagged commit, so a rerun on the old tag will
still attempt macOS. Tag replacement and publication require separate
authorization.

### 0.2.0 candidate

Added `rank_bounds()` on lists, keyed lists, sets, and mappings. It returns
the half-open slice for the current ordering and shares its bisect and
rank lookups with `count_range()`. Added `is_keyed()`, with guarded stubs
that expose the existing key-only methods while retaining the collection's
element or mapping types. Runtime classes and dependencies are unchanged.
The package version is 0.2.0. The installation command correction and
release notes are included in this candidate.

Verified 413 tests and doctests plus the separately collected inherited
benchmark doctest on Linux CPython 3.11.9, 3.12.16, 3.13.18, 3.14.10, and
3.15.2. Ruff, Sphinx with warnings as errors, and the type runner passed,
including 11 expected negative diagnostics and four stub modules. Built
from a clean stage and checked the wheel rebuilt by `python -m build` from
the sdist. Strict Twine and the archive license, metadata, and stubs
inspection passed. In a clean environment outside the checkout the
installed wheel passed eight smoke cases and the type runner.

The candidate artifacts are
`dist/rc-0.2.0/rankedcollections-0.2.0-py3-none-any.whl` and
`dist/rc-0.2.0/rankedcollections-0.2.0.tar.gz`.

Paired local timings compared the previous code with the final candidate
on Linux CPython 3.13.18. The unkeyed list count took 10.03 ms versus 9.17 ms
per batch of 4,000 queries, about 0.21 µs more per query. Other measured
count and construction medians were within 4.1%. Raw paired samples are in
`dist/benchmark-evidence/0.2.0-range.json`. The comparison script used for
this run is `/tmp/ranked-02-timing.py`, with the previous package snapshot
path recorded in `/tmp/ranked-02-baseline-path`.

The hosted CI run and publishing for 0.2.0 are pending. After the candidate
commit reaches `main` and passes CI, pushing `v0.2.0` starts the existing
Trusted Publishing workflow.
