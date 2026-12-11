Range counts
============

``count_range(minimum=None, maximum=None, inclusive=(True, True))`` counts
elements between bounds in collection order. On mappings it counts keys.
Keyed containers apply their ordering function to each supplied bound as
``irange`` does. ``None`` leaves the endpoint open without calling the key.
Equal bounds count ties when both endpoints are included. Reversed or empty
ranges count zero.

``count_key_range`` accepts already-transformed ordering keys with the same
argument names. It is available on ``RankedKeyList`` and forwarded on keyed
``RankedSet`` and ``RankedDict`` instances. Access on an unkeyed set or dict
raises ``AttributeError``, as with ``irange_key``.

    >>> from operator import neg
    >>> from rankedcollections import RankedSet
    >>> descending = RankedSet([1, 2, 3, 3], key=neg)
    >>> descending.count_range(3, 1)
    3
    >>> descending.count_key_range(-3, -1, (False, True))
    2

The ``inclusive`` argument must be an iterable of exactly two booleans.
Passing the wrong number raises ``ValueError``. Non-iterables and non-boolean
entries raise ``TypeError``. Comparison exceptions propagate normally.

Counting uses at most two bisections with positional index lookups. The
first lookup that needs the index can build it over the current blocks.
The count does not traverse the matches or allocate per match.
