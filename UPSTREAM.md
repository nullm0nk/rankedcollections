# Upstream provenance

Ranked Collections derives from [Sorted Containers](https://github.com/grantjenks/python-sortedcontainers)
by Grant Jenks, version 2.4.0 at commit
`3ac358631f58c1347f1d6d2d92784117db0f38ed`. The supplied reference
checkout was clean and its origin matched that repository. The upstream
snapshot had no NOTICE file. Its original license notice is in
`LICENSE.upstream`, alongside the full Apache-2.0 license and this project's
NOTICE.

The port renames modules and types, removes the legacy alias, and adds range
counting and consumer typing. It updates packaging, testing, CI and docs.
Inherited files that were changed carry individual modification notices.
The upstream release history is preserved under `docs/archive` with a relocation notice.

The source snapshot also contains a Raymond Hettinger comparison recipe
whose notice is not bundled by upstream. The recipe is kept in the untouched
reference only. Optional comparative benchmark code can still run without it.
Historical benchmark charts, promotional assets, talks and deployment wiring
are kept in the reference. Historical measurements do not describe this release.
