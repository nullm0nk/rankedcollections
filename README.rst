.. Modified for Ranked Collections.

Ranked Collections
==================

**Sorted lists, sets, and mappings with positional access.**

Get the smallest item, slice the largest keys, or count a range while your
collection stays sorted as you update it. Ranked Collections runs on Python
3.11 or later and has zero runtime dependencies.

Quickstart
----------

From a checkout, install with:

.. code-block:: console

    python -m pip install .

RankedList
~~~~~~~~~~

Keep duplicates in order and count matches between two bounds.

.. code-block:: pycon

    >>> from rankedcollections import RankedList
    >>> scores = RankedList([8, 2, 5, 5, 3])
    >>> scores[:3]
    [2, 3, 5]
    >>> scores.add(4)
    >>> scores.count_range(4, 5)
    3
    >>> scores.count_range(4, 5, inclusive=(False, True))
    2

RankedSet
~~~~~~~~~

Keep one copy of each value and look up its position in sorted order.

.. code-block:: pycon

    >>> from rankedcollections import RankedSet
    >>> letters = RankedSet('abracadabra')
    >>> letters[:]
    ['a', 'b', 'c', 'd', 'r']
    >>> letters.bisect_left('c')
    2

RankedDict
~~~~~~~~~~

Iterate by sorted key and take slices from the live mapping views.

.. code-block:: pycon

    >>> from rankedcollections import RankedDict
    >>> jobs = RankedDict({30: 'sync', 10: 'index', 20: 'backup'})
    >>> jobs.items()[:2]
    [(10, 'index'), (20, 'backup')]
    >>> jobs.count_range(10, 20)
    2

Custom ordering
~~~~~~~~~~~~~~~

Use an ordering function when the values should sort by something other
than their natural order. For example, count words of a given length
without iterating over the matches.

.. code-block:: pycon

    >>> from rankedcollections import RankedKeyList
    >>> words = RankedKeyList(['pear', 'fig', 'plum'], key=len)
    >>> words[:]
    ['fig', 'pear', 'plum']
    >>> words.count_key_range(4, 4)
    2

.. end of documentation quickstart

Documentation
-------------

- `Collection guide <https://github.com/nullm0nk/rankedcollections/blob/main/docs/introduction.rst>`_
- `Range counts <https://github.com/nullm0nk/rankedcollections/blob/main/docs/ranges.rst>`_
- `Typing examples <https://github.com/nullm0nk/rankedcollections/blob/main/docs/typing.rst>`_
- `Migration from Sorted Containers <https://github.com/nullm0nk/rankedcollections/blob/main/docs/migration.rst>`_
- `Development and releases <https://github.com/nullm0nk/rankedcollections/blob/main/docs/development.rst>`_

.. end of repository links

Attribution
-----------

Ranked Collections is an independent Apache-2.0 derivative of Grant Jenks's
Sorted Containers. See `UPSTREAM.md <https://github.com/nullm0nk/rankedcollections/blob/main/UPSTREAM.md>`_
for the original author credit and source snapshot, and
`NOTICE <https://github.com/nullm0nk/rankedcollections/blob/main/NOTICE>`_
and `LICENSE.upstream <https://github.com/nullm0nk/rankedcollections/blob/main/LICENSE.upstream>`_
for the preserved notices.
