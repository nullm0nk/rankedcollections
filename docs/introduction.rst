.. Modified for Ranked Collections.

Ranked Collections Introduction
===============================

.. currentmodule:: rankedcollections

.. contents::
   :local:


Sorted List
-----------

At the core of :doc:`Ranked Collections<index>` is the mutable sequence data
type :class:`RankedList`. The :class:`RankedList` maintains its values in
ascending sort order. As with Python's built-in list data type,
:class:`RankedList` supports duplicate elements and fast random-access
indexing.

    >>> from rankedcollections import RankedList
    >>> sl = RankedList()

Values may be added to a :class:`RankedList` using either
:func:`RankedList.update` or :func:`RankedList.add`. When doing so, the list
remains sorted.

    >>> sl.update([5, 1, 3, 4, 2])
    >>> sl
    RankedList([1, 2, 3, 4, 5])
    >>> sl.add(0)
    >>> sl
    RankedList([0, 1, 2, 3, 4, 5])

Several methods may be used to remove elements by value or by index. The
methods :func:`RankedList.discard` and :func:`RankedList.remove` remove
elements by value. And the methods :func:`RankedList.pop` and
:func:`RankedList.__delitem__` remove elements by index. All values may be
removed using :func:`RankedList.clear`.

    >>> sl.remove(0)
    >>> sl.discard(1)
    >>> sl
    RankedList([2, 3, 4, 5])
    >>> sl.pop()
    5
    >>> del sl[1]
    >>> sl
    RankedList([2, 4])
    >>> sl.clear()

Because :class:`RankedList` is sorted, it supports efficient lookups by value
or by index. When accessing values by index, the :class:`RankedList` can be
used as an `order statistic tree`_.  Rather than performing a linear scan,
values can be found in logarithmic time by repeatedly bisecting the internal
tree structure.  Methods for looking up values are
:func:`RankedList.__contains__`, :func:`RankedList.count`,
:func:`RankedList.index`, :func:`RankedList.bisect_left`,
:func:`RankedList.bisect_right`, and :func:`RankedList.__getitem__`.

    >>> sl = RankedList('abbcccddddeeeee')
    >>> 'f' in sl
    False
    >>> sl.count('e')
    5
    >>> sl.index('c')
    3
    >>> sl[3]
    'c'
    >>> sl.bisect_left('d')
    6
    >>> sl.bisect_right('d')
    10
    >>> sl[6:10]
    ['d', 'd', 'd', 'd']

Several methods can be used to iterate values in a :class:`RankedList`. There
are the typical sequence iterators: :func:`RankedList.__iter__` and
:func:`RankedList.__reversed__`. There are also methods for iterating by value
or by index using :func:`RankedList.irange` and
:func:`RankedList.islice`. These methods produce iterators that are faster than
repeatedly indexing the :class:`RankedList`.

    >>> sl = RankedList('acegi')
    >>> list(iter(sl))
    ['a', 'c', 'e', 'g', 'i']
    >>> list(reversed(sl))
    ['i', 'g', 'e', 'c', 'a']
    >>> list(sl.irange('b', 'h'))
    ['c', 'e', 'g']
    >>> list(sl.islice(1, 4))
    ['c', 'e', 'g']

A :class:`RankedList` also supports the typical sequence operators
:func:`RankedList.__add__` and :func:`RankedList.__mul__` as well as their
in-place counterparts.

    >>> sl = RankedList('abc')
    >>> sl + sl
    RankedList(['a', 'a', 'b', 'b', 'c', 'c'])
    >>> sl * 3
    RankedList(['a', 'a', 'a', 'b', 'b', 'b', 'c', 'c', 'c'])
    >>> sl += 'de'
    >>> sl
    RankedList(['a', 'b', 'c', 'd', 'e'])
    >>> sl *= 2
    >>> sl
    RankedList(['a', 'a', 'b', 'b', 'c', 'c', 'd', 'd', 'e', 'e'])

Although :class:`RankedList` implements most of the mutable sequence methods,
there are five which are not implemented. Each of these methods assigns a value
at an index which is not supported by :class:`RankedList`.

    >>> sl = RankedList('abcde')
    >>> sl[2] = 'c'
    Traceback (most recent call last):
      ...
    NotImplementedError: use ``del sl[index]`` and ``sl.add(value)`` instead
    >>> sl.reverse()
    Traceback (most recent call last):
      ...
    NotImplementedError: use ``reversed(sl)`` instead
    >>> sl.append('f')
    Traceback (most recent call last):
      ...
    NotImplementedError: use ``sl.add(value)`` instead
    >>> sl.extend(['f', 'g', 'h'])
    Traceback (most recent call last):
      ...
    NotImplementedError: use ``sl.update(values)`` instead
    >>> sl.insert(5, 'f')
    Traceback (most recent call last):
      ...
    NotImplementedError: use ``sl.add(value)`` instead

Comparison with :class:`RankedList` uses lexicographical ordering as with other
sequence types.

Refer to the :doc:`Sorted List documentation<rankedlist>` for additional
parameters, more examples, and descriptions of runtime complexity.

.. _`order statistic tree`: https://en.wikipedia.org/wiki/Order_statistic_tree


Sorted-key List
---------------

The :doc:`Ranked Collections<index>` project also maintains a specialized
sorted-list-like type that accepts a key-parameter as found in Python's
built-in `sorted` function. :class:`RankedKeyList` provides the same
functionality as :class:`RankedList` but maintains the order of contained
values based on the applied key-function. This simplifies the pattern of boxing
and un-boxing which would otherwise be required.

    >>> from operator import neg
    >>> from rankedcollections import RankedKeyList
    >>> skl = RankedKeyList(key=neg)

The key function extracts a comparison key for ordering items in the list. In
our example above we apply the negation operator. In the example above, a
sorted list of integers would be ordered in descending sort order.

You can also construct a :class:`RankedKeyList` using the :class:`RankedList`
type by passing a key-function to the initializer.

    >>> from rankedcollections import RankedList
    >>> values = RankedList([1, 2, 3, 4, 5], key=neg)
    >>> values
    RankedKeyList([5, 4, 3, 2, 1], key=<built-in function neg>)
    >>> isinstance(values, RankedList)
    True
    >>> issubclass(RankedKeyList, RankedList)
    True
    >>> values.key
    <built-in function neg>

:class:`RankedKeyList` adds three additional methods to the :class:`RankedList`
type. They are :func:`RankedKeyList.bisect_key_left`,
:func:`RankedKeyList.bisect_key_right`, and :func:`RankedKeyList.irange_key`.
Each of these methods accepts the key rather than the value for its
:class:`RankedList` counterpart.

    >>> skl = RankedKeyList([1, 2, 3, 4, 5], key=neg)
    >>> skl
    RankedKeyList([5, 4, 3, 2, 1], key=<built-in function neg>)
    >>> skl.bisect_key_left(-4.5)
    1
    >>> skl.bisect_key_right(-1.5)
    4
    >>> list(skl.irange_key(-4.5, -1.5))
    [4, 3, 2]

Refer to the :doc:`Sorted List documentation<rankedlist>` for additional
parameters, more examples, and descriptions of runtime complexity.


Caveats
-------

:doc:`Ranked Collections<index>` data types have three requirements:

1. The comparison value or key must have a `total ordering`_.

2. The comparison value or key must not change while the value is stored in the
   sorted container.

3. If the key-function parameter is used, then equal values must have equal
   keys.

If any of these three requirements are violated then the warranty of
:doc:`Ranked Collections<index>` is void and it will not behave correctly. While
it may be possible to design useful data types that do not have these
requirements, these are the caveats of :doc:`Ranked Collections<index>` and they
match those of other sorted collections. Each of these
requirements allow for optimizations and together they are an attempt to find
the right tradeoff between functionality and performance.

Let's look at some examples of what works and what doesn't. In Python, all
objects inherit from ``object`` which provides a default implementation of
equality. In pseudocode, the object type looks something like:

    >>> class Object:
    ...     def __eq__(self, other):
    ...         return id(self) == id(other)

The default implementation defines equality in terms of identity. Note that
`Object` does not define comparison methods like less-than or
greater-than. While Python objects are comparable by default in Python 2, the
feature was removed in Python 3. Instances of `object` can *not* be stored in a
:class:`RankedList`.

We can extend this example by creating our own `Record` data type with `name`
and `rank` attributes.

    >>> class Record(object):
    ...     def __init__(self, name, rank):
    ...         self.name = name
    ...         self.rank = rank
    ...     def __eq__(self, other):
    ...         return self.name == other.name

The `Record` type defines equality in terms of its `name` attribute which may
be thought of as a record identifier. Each `Record` also has a `rank` which
would be useful for ranking records in sorted order. The `Record` type does not
define comparison operators and so can *not* be stored in a
:class:`RankedList`.

    >>> alice1 = Record('alice', 1)
    >>> bob2 = Record('bob', 2)
    >>> carol3 = Record('carol', 3)

Since the `rank` attribute is intended for ordering records, the key-function
presents a tempting but invalid use for ordering records::

    >>> get_rank = lambda record: record.rank
    >>> sl = RankedList([alice1, bob2, carol3], key=get_rank)

Although the sorted list now appears to work, the requirements have been
invalidated. Specifically #3, since it is now possible for equal values to have
inequal keys::

    >>> bob4 = Record('bob', 4)
    >>> bob2 == bob4  # Equal values.
    True
    >>> get_rank(bob2) == get_rank(bob4)
    False
    >>> # ^-- Equal values should have equal keys.
    >>> bob4 in sl  # <-- Here's the problem. BAD!
    False

In the example above, `bob4` can not be found in `sl` because although `bob2`
and `bob4` are equal, the corresponding keys are not equal. The mistake is a
bit easier to see without the key-function. The key-function defined
comparisons between records like so::

    >>> class Record(object):
    ...     def __init__(self, name, rank):
    ...         self.name = name
    ...         self.rank = rank
    ...     def __eq__(self, other):
    ...         return self.name == other.name
    ...     def __lt__(self, other):
    ...         return self.rank < other.rank

Written as above, equality between objects is more clearly seen as unrelated to
ordering between objects. This is the most common mistake made when using
:doc:`Ranked Collections<index>`. The `Record` type now also violates
requirement #1 because equal instances can also be strictly less than each
other::

    >>> bob2 = Record('bob', 2)
    >>> bob4 = Record('bob', 4)
    >>> bob2 == bob4
    True
    >>> bob2 < bob4  # <-- Here's the problem. BAD!
    True

In the above example, `bob2` and `bob4` are equal to each other while `bob2` is
also strictly less than `bob4`. The `Record` type therefore does not have a
`total ordering`_. In pseudocode the three requirements for a `total ordering`_
are:

I. If ``a <= b and b <= a`` then ``a == b``.

II. And if ``a <= b and b <= c`` then ``a <= c``.

III. And ``a <= b or b <= a``.

Intuitively, a `total ordering`_ is best understood through integer and string
types. Each of these common types defines a `total ordering`_ and can be used
for comparisons in :doc:`Ranked Collections<index>`. Of the built-in types in
Python, these have a `total ordering`_:

1. Integers

2. Strings and bytes.

3. All floating-point numbers except ``float('nan')``.

4. Sequences like `list` and `tuple` of values with a total ordering.

There are also some built-in Python types and values which lack a total
ordering:

1. Sets and frozensets (not a total ordering).

2. ``float('nan')`` (not a total ordering).

3. Mapping types (not comparable, changed in Python 3).

The best way to fix the `Record` type is to define equality and comparison in
terms of the same fields.

    >>> class Record(object):
    ...     def __init__(self, name, rank):
    ...         self.name = name
    ...         self.rank = rank
    ...     def _cmp_key(self):
    ...         return (self.rank, self.name)
    ...     def __eq__(self, other):
    ...         return self._cmp_key() == other._cmp_key()
    ...     def __lt__(self, other):
    ...         return self._cmp_key() < other._cmp_key()

The example above uses a comparison-key method named `_cmp_key` and the
lexicographical ordering semantics of tuples to define equality and comparison
in terms of the `rank` and `name` fields. It would also be possible to omit the
`Record.__lt__` method and instead use a key-function which called
`record._cmp_key()`. But the key-function will take more memory and be slower
as it uses a :class:`RankedKeyList` which stores a reference to the key for
every value.

The `Record` example above is complicated by equality defined as those objects
with equal names. When using equality inherited from `object`, that is, defined
in terms of instance identity, the situation is simplified. For example:

    >>> class Record(object):
    ...     def __init__(self, name, rank):
    ...         self.name = name
    ...         self.rank = rank
    ...     def __lt__(self, other):
    ...         return self.rank < other.rank

The `Record` type now can be stored in :class:`RankedList` because equality
based on instance identity guarantees the `rank` attributes are equal so long
as its value has a `total ordering`_.

    >>> alice1 = Record('alice', 1)
    >>> bob2 = Record('bob', 2)
    >>> carol3 = Record('carol', 3)
    >>> bob4 = Record('bob', 4)
    >>> bob2 != bob4  # <-- Different instances, so unequal. GOOD!
    True
    >>> sl = RankedList([alice1, bob2, carol3, bob4])
    >>> bob2 in sl
    True
    >>> bob4 in sl
    True

The above example displays that all three requirements are followed:

1. The comparison key, `rank`, is an integer, which has a `total ordering`_.

2. The comparison key does not change while the value is stored in the sorted
   container.

3. Equal `Record` instances have equal `rank` attributes based on instance
   identity.

These examples can be summarized in two pieces of advice:

1. If the data type defines its own equality, that is ``__eq__``, then make
   sure the comparison methods or key-function define a `total ordering`_ and
   equal values have equal comparison keys.

2. If the data type does not define equality then it inherits equality from
   `object` and uses instance identity. Compare objects using comparison
   methods like ``__lt__`` or the key-function. The compared values must have a
   `total ordering`_.

Another invalid use case of :class:`RankedKeyList` occurs when the key-function
returns a different comparison key for a given value while the value is stored
in the sorted container.

    >>> from random import random
    >>> key_func = lambda value: random()
    >>> sl = RankedList([1, 2, 3, 4, 5], key=key_func)
    >>> # ^-- Corrupt sorted list.
    >>> 3 in sl
    False
    >>> key_func(1) == key_func(1)  # <-- Here's the problem. BAD!
    False

The example above violates two requirements of sorted lists: equal values must
have equal keys and the key function must return the same key for the given
value while the value is stored in the sorted container. The `random`
key-function does not reliably return the same key for a given value. The order
of values in a sorted container can be made arbitrary and reliable by changing
the key-function like so:

    >>> from random import seed
    >>> def key_func(value):
    ...     "Key-function for arbitrary but reliable order."
    ...     seed(value)
    ...     return random()

Another way the problem above manifests itself is when the comparison key of an
object is mutated while the object is stored in the :class:`RankedList`. Using
the `Record` definition from above:

    >>> class Record(object):
    ...     def __init__(self, name, rank):
    ...         self.name = name
    ...         self.rank = rank
    ...     def __lt__(self, other):
    ...         return self.rank < other.rank
    >>> alice1 = Record('alice', 1)
    >>> bob2 = Record('bob', 2)
    >>> carol3 = Record('carol', 3)
    >>> sl = RankedList([alice1, bob2, carol3])
    >>> bob2 in sl
    True

Python objects are typically mutable so while the above example works and is
correct, there's nothing preventing a modification to the `rank` of a `Record`.
If the `rank` is modified while the `Record` instance is stored in the
:class:`RankedList`, then the container is corrupted.

    >>> bob2.rank = 20  # <-- Here's the problem. BAD!
    >>> bob2 in sl
    False

The `Record` instance `bob2` can no longer be found in the :class:`RankedList`
because modifying the `rank` changed its sort order position without updating
its position in `sl`. To modify the sorted order position, :func:`remove
<RankedList.remove>` the value, update it, and then :func:`add
<RankedList.add>` the value back again.

Similar limitations also apply to Python's `dict` data type which can be
corrupted by modifying the hash of a key while the item is stored in the
`dict`. The hashing protocol also requires that equal keys have equal hashes.

One final caveat: indexing a sorted list is fast but not as fast as indexing
Python's built-in list data type. The runtime complexity for indexing a sorted
list is `O(log(n))` while it is `O(1)` for Python's built-in list data type.
Indexing a sorted list requires building and maintaining a positional index
which is not built if not necessary. The index is fast and light on memory
overhead but avoid positional indexing if able. Indexing at the front or back,
indexes like `0` and `-1`, is optimized and will not require the positional
index.

.. _`total ordering`: https://en.wikipedia.org/wiki/Total_order


Sorted Dict
-----------

Built atop Python's built-in `dict` data type and :class:`RankedList` is the
mutable mapping data type :class:`RankedDict`. Sorted dict keys are maintained
in sorted order. The design of :class:`RankedDict` is simple: sorted dict
inherits from `dict` to store items and maintains a sorted list of
keys. :class:`RankedDict` keys must be hashable and comparable. The hash and
total ordering of keys must not change while they are stored in the
:class:`RankedDict`.

    >>> from rankedcollections import RankedDict
    >>> sd = RankedDict()

Items may be added to a :class:`RankedDict` using
:func:`RankedDict.__setitem__`, :func:`RankedDict.update` or
:func:`RankedDict.setdefault`. When doing so, the keys remain sorted.

    >>> sd['e'] = 5
    >>> sd['b'] = 2
    >>> sd
    RankedDict({'b': 2, 'e': 5})
    >>> sd.update({'d': 4, 'c': 3})
    >>> sd
    RankedDict({'b': 2, 'c': 3, 'd': 4, 'e': 5})
    >>> sd.setdefault('a', 1)
    1
    >>> sd
    RankedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5})

Several methods may be used to remove items by key or by index. The methods
:func:`RankedDict.__delitem__` and :func:`RankedDict.pop` remove items by
key. And the method :func:`RankedDict.popitem` removes items by index.

    >>> del sd['d']
    >>> sd.pop('c')
    3
    >>> sd.popitem(index=-1)
    ('e', 5)
    >>> sd
    RankedDict({'a': 1, 'b': 2})

Because :class:`RankedDict` uses both `dict` and :class:`RankedList`, there are
many methods for looking up keys from each type. The mapping interface supports
:func:`RankedDict.__getitem__`, :func:`RankedDict.__contains__`,
:func:`RankedDict.get`, and :func:`RankedDict.peekitem`.

    >>> sd['b']
    2
    >>> 'c' in sd
    False
    >>> sd.get('z') is None
    True
    >>> sd.peekitem(index=-1)
    ('b', 2)

The sequence interface supports the same lookup methods as those provided by
:class:`RankedList`.

    >>> sd.bisect_right('b')
    2
    >>> sd.index('a')
    0
    >>> list(sd.irange('a', 'z'))
    ['a', 'b']

The keys, items, and values views also support both set semantics and sequence
semantics with optimized methods for lookups by index.

    >>> keys = sd.keys()
    >>> keys[0]
    'a'
    >>> items = sd.items()
    >>> items[-1]
    ('b', 2)
    >>> values = sd.values()
    >>> values[:]
    [1, 2]

The :class:`RankedDict` initializer supports one additional position argument.
The positional argument must come before any sequences, mappings, or keyword
arguments used to initialize the items in a :class:`RankedDict`. The first
positional argument is an optional callable key-function used to extract a
comparison key from the keys of the :class:`RankedDict`. For example, to
construct a :class:`RankedDict` with integer keys in descending order:

    >>> sd = RankedDict(neg, enumerate('abc', start=1))
    >>> sd
    RankedDict(<built-in function neg>, {3: 'c', 2: 'b', 1: 'a'})
    >>> keys = sd.keys()
    >>> list(keys)
    [3, 2, 1]

Because :class:`RankedDict` inherits from `dict`, the `__missing__` method can
be used to give missing keys a default value. Customizing the `__missing__`
method creates a kind of `defaultdict` like that in the `collections` module.

    >>> class DefaultRankedDict(RankedDict):
    ...     def __missing__(self, key):
    ...         value = 0
    ...         self[key] = value
    ...         return value
    >>> dsd = DefaultRankedDict()
    >>> dsd['z']
    0

Refer to the :doc:`Sorted Dict documentation<rankeddict>` for additional
parameters, more examples, and descriptions of runtime complexity.


Sorted Set
----------

Standing on the shoulder's of Python's built-in `set` data type and
:class:`RankedList` is the mutable set data type :class:`RankedSet`. Sorted set
values are maintained in sorted order. The design of :class:`RankedSet` is
simple: sorted set uses Python's built-in `set` for set-operations and
maintains a sorted list of values. Values stored in a :class:`RankedSet` must
be hashable and comparable.  The hash and total ordering of values must not
change while they are stored in the :class:`RankedSet`.

    >>> from rankedcollections import RankedSet
    >>> ss = RankedSet()

:class:`RankedSet` implements optimized versions of the core mutable set
methods: :func:`RankedSet.__contains__`, :func:`RankedSet.add`,
:func:`RankedSet.update`, :func:`RankedSet.discard`, and the more strict
:func:`RankedSet.remove`.

    >>> ss.add('c')
    >>> ss.add('a')
    >>> ss.add('b')
    >>> ss
    RankedSet(['a', 'b', 'c'])
    >>> 'c' in ss
    True
    >>> ss.discard('a')
    >>> ss.remove('b')
    >>> _ = ss.update('def')
    >>> ss
    RankedSet(['c', 'd', 'e', 'f'])

:class:`RankedSet` also behaves like a sequence with
:func:`RankedSet.__getitem__` and :func:`RankedSet.__reversed__` methods. And
includes the mutable sequence methods :func:`RankedSet.__delitem__` and
:func:`RankedSet.pop`.

    >>> ss[0]
    'c'
    >>> list(reversed(ss))
    ['f', 'e', 'd', 'c']
    >>> del ss[0]
    >>> ss.pop(index=-1)
    'f'
    >>> ss
    RankedSet(['d', 'e'])

Set-operation methods like :func:`RankedSet.difference`,
:func:`RankedSet.intersection`, :func:`RankedSet.symmetric_difference`, and
:func:`RankedSet.union`, as well as their in-place counterparts and operators
are all supported.

    >>> abcd = RankedSet('abcd')
    >>> cdef = RankedSet('cdef')
    >>> abcd.difference(cdef)
    RankedSet(['a', 'b'])
    >>> abcd.intersection(cdef)
    RankedSet(['c', 'd'])
    >>> abcd.symmetric_difference(cdef)
    RankedSet(['a', 'b', 'e', 'f'])
    >>> abcd.union(cdef)
    RankedSet(['a', 'b', 'c', 'd', 'e', 'f'])
    >>> abcd | cdef
    RankedSet(['a', 'b', 'c', 'd', 'e', 'f'])
    >>> abcd |= cdef
    >>> abcd
    RankedSet(['a', 'b', 'c', 'd', 'e', 'f'])

Several :class:`RankedList` methods are also exposed on :class:`RankedSet`
objects like :func:`RankedList.bisect`, :func:`RankedList.index`,
:func:`RankedList.irange`, and :func:`RankedList.islice` just as with
:class:`RankedDict`.

    >>> ss = RankedSet('abcdef')
    >>> ss.bisect('d')
    4
    >>> ss.index('f')
    5
    >>> list(ss.irange('b', 'e'))
    ['b', 'c', 'd', 'e']
    >>> list(ss.islice(-3))
    ['d', 'e', 'f']

Like :class:`RankedList` an additional `key` parameter can be used to
initialize the :class:`RankedSet` with a callable which is used to extract a
comparison key.

    >>> ss = RankedSet([1, 2, 3], key=neg)
    >>> ss
    RankedSet([3, 2, 1], key=<built-in function neg>)

Sorted set comparisons use subset and superset relations. Two sorted sets are
equal if and only if every element of each sorted set is contained in the other
(each is a subset of the other). A sorted set is less than another sorted set
if and only if the first sorted set is a proper subset of the second sorted set
(is a subset, but is not equal). A sorted set is greater than another sorted
set if and only if the first sorted set is a proper superset of the second
sorted set (is a superset, but is not equal). The comparison semantics of
sorted sets do not define a total ordering.

Refer to the :doc:`Sorted Set documentation<rankedset>` for additional
parameters, more examples, and descriptions of runtime complexity.
