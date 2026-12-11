Migrating from Sorted Containers
================================

Change imports from ``sortedcontainers`` to ``rankedcollections`` and use
these names.

* ``SortedList`` → ``RankedList``
* ``SortedKeyList`` and the removed alias ``SortedListWithKey`` → ``RankedKeyList``
* ``SortedSet`` → ``RankedSet``
* ``SortedDict`` → ``RankedDict``
* ``SortedKeysView`` → ``RankedKeysView``
* ``SortedItemsView`` → ``RankedItemsView``
* ``SortedValuesView`` → ``RankedValuesView``

The public submodules are ``rankedlist``, ``rankedset``, and
``rankeddict``. This is an intentional import and class-name break. There
is no old import shim.

Existing pickles reference the original namespace. To migrate trusted data,
load it with the original library and rebuild the collection using the new
classes before saving it again. Handle ordering functions explicitly if the
data uses them.

Keep values and ordering keys stable while they are in a collection. Use
external synchronization if different threads access and mutate a collection.
See the archived upstream release history in ``docs/archive`` for changes
that predate the Ranked Collections project.
