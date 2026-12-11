<!-- Modified for Ranked Collections. -->

# Ranked Collections

[![PyPI version](https://img.shields.io/pypi/v/rankedcollections)](https://pypi.org/project/rankedcollections/)
[![CI status](https://github.com/nullm0nk/rankedcollections/actions/workflows/integration.yml/badge.svg?branch=main)](https://github.com/nullm0nk/rankedcollections/actions/workflows/integration.yml)
[![Python 3.11 or later](https://img.shields.io/badge/python-3.11%2B-blue)](https://pypi.org/project/rankedcollections/)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-blue)](https://github.com/nullm0nk/rankedcollections/blob/main/LICENSE)

[![Monthly downloads](https://img.shields.io/pypi/dm/rankedcollections)](https://pypistats.org/packages/rankedcollections)
[![Weekly downloads](https://img.shields.io/pypi/dw/rankedcollections)](https://pypistats.org/packages/rankedcollections)
[![Total downloads](https://api.pepy.tech/badge/rankedcollections)](https://pepy.tech/projects/rankedcollections)

**Sorted lists, sets, and mappings with positional access.**

Keep data in order as you update it. Read the lowest score, slice the next jobs
by priority, or count values in a range. Ranked Collections is pure Python,
requires Python 3.11 or later, and has zero runtime dependencies.

## Quickstart

Install from PyPI:

```sh
pip install rankedcollections
```

A `RankedList` keeps duplicates, makes slices available in sorted order, and
counts matches between two bounds.

```pycon
>>> from rankedcollections import RankedList
>>> scores = RankedList([42, 12, 27, 27, 50])
>>> scores.add(18)
>>> scores[:3]
[12, 18, 27]
>>> scores.count_range(18, 30)
3
>>> scores.rank_bounds(18, 30)
(1, 4)

```

## Choose a collection

| Collection | Use it for | Example |
| --- | --- | --- |
| `RankedList` | Ordered values that can repeat | `scores[:3]` |
| `RankedKeyList` | Values ordered by a function, such as a record's priority | `RankedKeyList(words, key=len)` |
| `RankedSet` | Unique values with membership tests and positional access | `labels[0]` |
| `RankedDict` | Key-value pairs with sorted keys and sliceable views | `jobs.items()[:2]` |

### Work with sorted keys

A `RankedDict` keeps keys ordered as you add or remove entries. Its live mapping
views support indexing and slicing, and range counts apply to keys.

```pycon
>>> from rankedcollections import RankedDict, RankedSet
>>> jobs = RankedDict({30: "sync", 10: "index", 20: "backup"})
>>> jobs.items()[:2]
[(10, 'index'), (20, 'backup')]
>>> jobs.count_range(10, 20)
2
>>> labels = RankedSet(["ready", "queued", "ready"])
>>> labels[:]
['queued', 'ready']

```

### Count by a custom ordering key

Pass already-transformed bounds to `count_key_range`. Here, the bounds are word
lengths. The count uses bisection and positional lookups, so it can skip
traversing the matches.

```pycon
>>> from rankedcollections import RankedKeyList
>>> words = RankedKeyList(["pear", "fig", "plum"], key=len)
>>> words.count_key_range(4, 4)
2

```

## Documentation

- [Collection guide](https://github.com/nullm0nk/rankedcollections/blob/main/docs/introduction.rst) · [Range queries](https://github.com/nullm0nk/rankedcollections/blob/main/docs/ranges.rst) · [Typing examples](https://github.com/nullm0nk/rankedcollections/blob/main/docs/typing.rst)
- [Migration from Sorted Containers](https://github.com/nullm0nk/rankedcollections/blob/main/docs/migration.rst) · [Changelog](https://github.com/nullm0nk/rankedcollections/blob/main/CHANGELOG.md)
- [Development guide](https://github.com/nullm0nk/rankedcollections/blob/main/docs/development.rst) · [Security reporting](https://github.com/nullm0nk/rankedcollections/blob/main/SECURITY.md)

## License and attribution

Ranked Collections is an independent [Apache-2.0](https://github.com/nullm0nk/rankedcollections/blob/main/LICENSE)
derivative of Grant Jenks's Sorted Containers. See the
[upstream provenance](https://github.com/nullm0nk/rankedcollections/blob/main/UPSTREAM.md),
[NOTICE](https://github.com/nullm0nk/rankedcollections/blob/main/NOTICE), and
[original license notice](https://github.com/nullm0nk/rankedcollections/blob/main/LICENSE.upstream).
