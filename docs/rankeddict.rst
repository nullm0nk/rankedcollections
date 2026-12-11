.. Modified for Ranked Collections.

.. automodule:: rankedcollections.rankeddict


RankedDict
..........

.. autoclass:: rankedcollections.RankedDict
   :show-inheritance:

   .. automethod:: __init__
   .. autoattribute:: key
   .. automethod:: __getitem__
   .. automethod:: __setitem__
   .. automethod:: __delitem__
   .. automethod:: __iter__
   .. automethod:: __len__
   .. automethod:: setdefault
   .. automethod:: update
   .. automethod:: clear
   .. automethod:: pop
   .. automethod:: popitem
   .. automethod:: __contains__
   .. automethod:: get
   .. automethod:: peekitem
   .. automethod:: keys
   .. automethod:: items
   .. automethod:: values
   .. automethod:: copy
   .. automethod:: fromkeys
   .. automethod:: __reversed__
   .. automethod:: __eq__
   .. automethod:: __ne__
   .. automethod:: __repr__
   .. automethod:: _check

   Sorted list methods (applies to keys):

   * :func:`RankedList.bisect_left`
   * :func:`RankedList.bisect_right`
   * :func:`RankedList.count`
   * :func:`RankedList.index`
   * :func:`RankedList.irange`
   * :func:`RankedList.islice`
   * :func:`RankedList._reset`

   Additional sorted list methods, if key-function used:

   * :func:`RankedKeyList.bisect_key_left`
   * :func:`RankedKeyList.bisect_key_right`
   * :func:`RankedKeyList.irange_key`


RankedKeysView
..............

.. autoclass:: rankedcollections.RankedKeysView
   :show-inheritance:

   .. automethod:: __getitem__


RankedItemsView
...............

.. autoclass:: rankedcollections.RankedItemsView
   :show-inheritance:

   .. automethod:: __getitem__


RankedValuesView
................

.. autoclass:: rankedcollections.RankedValuesView
   :show-inheritance:

   .. automethod:: __getitem__

See :doc:`ranges` for range counts, rank boundaries, and keyed forwarding.
