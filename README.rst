.. Modified for Ranked Collections.

Ranked Collections
==================

Ranked Collections provides mutable sorted lists, sets and dictionaries with
positional access and range queries. It is written in pure Python and has no
runtime dependencies. Version 0.1.0 is a local release candidate.

::

    >>> from rankedcollections import RankedDict, RankedKeyList, RankedList
    >>> numbers = RankedList([1, 2, 2, 3, 5])
    >>> numbers.count_range(2, 3)
    3
    >>> numbers.count_range(2, 3, (False, True))
    1
    >>> numbers.count_range()
    5
    >>> numbers.count_range(5, 1)
    0
    >>> RankedDict({1: 'a', 3: 'b'}).count_range(1, 2)
    1
    >>> rows = RankedKeyList(['a', 'bb', 'cc', 'ddd'], key=len)
    >>> rows.count_key_range(2, 2)
    2

Install a locally built wheel with ``python -m pip install path/to/wheel.whl``.
The source tree includes Sphinx API documentation, typing examples and a
migration guide.

Attribution
-----------

Ranked Collections is an independent Apache-2.0 derivative of Grant Jenks's
Sorted Containers. See ``UPSTREAM.md``, ``LICENSE.upstream`` and ``NOTICE``
for original author credit and source snapshot details.
