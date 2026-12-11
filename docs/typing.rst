Typing
======

The package includes PEP 561 stubs. The collections and views also support
generic subscription at runtime.

    >>> from rankedcollections import RankedDict, RankedKeyList, RankedList, RankedSet
    >>> numbers: RankedList[int] = RankedList([1, 2, 2])
    >>> records: RankedKeyList[str] = RankedKeyList(['bb', 'a'], key=len)
    >>> labels: RankedSet[str] = RankedSet(records)
    >>> scores: RankedDict[str, int] = RankedDict({'a': 1, 'bb': 2})
    >>> records.count_key_range(2, 2), labels[0], scores.values()[:]
    (1, 'a', [1, 2])

``RankedList(iterable, key=...)`` returns a ``RankedKeyList`` at runtime.
Its conservative static return type is ``RankedList[T]``. Construct a
``RankedKeyList`` directly or narrow with ``isinstance`` to access its
key-only methods in typed code. The ordering key can differ from the element
type. The generic parameter tracks the stored type, so key bounds use
``object`` and their comparability is checked at runtime. Value bounds
use the stored type in the stubs. The runtime also allows values of other
types when comparisons or the ordering function accept them.

Key-only methods on sets and mappings are installed per instance. Use
``is_keyed`` to check for an ordering key and narrow the type in that branch.
The narrowed type retains the collection's normal methods and element types
and exposes ``bisect_key_*``, ``irange_key``, and ``count_key_range``.

    >>> from rankedcollections import is_keyed
    >>> labels = RankedSet(["queued", "running", "done"], key=len)
    >>> if is_keyed(labels):
    ...     print(labels.count_key_range(4, 6))
    2

``is_keyed`` also narrows a ``RankedList`` to ``RankedKeyList`` when it
returns true. Its result reflects the instance at the time of the check.

Runtime constructors also support mapping-like inputs to ``RankedDict`` and
combinations of positional data and keyword items. Static overloads describe
common forms and restrict keyword items to string-keyed dictionaries.

The stubs retain the runtime collection bases. A few narrowly scoped mypy
override exceptions reflect standard-library annotations that are narrower
than ranked views or whose operator typing differs from in-place mutation.
