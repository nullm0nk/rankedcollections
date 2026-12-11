# Modified for Ranked Collections.

"""Ranked Collections — sorted lists, sets and mappings


::

    >>> from rankedcollections import RankedList
    >>> sl = RankedList(['e', 'a', 'c', 'd', 'b'])
    >>> sl
    RankedList(['a', 'b', 'c', 'd', 'e'])
    >>> sl *= 1000000
    >>> sl.count('c')
    1000000
    >>> sl[-3:]
    ['e', 'e', 'e']
    >>> from rankedcollections import RankedDict
    >>> sd = RankedDict({'c': 3, 'a': 1, 'b': 2})
    >>> sd
    RankedDict({'a': 1, 'b': 2, 'c': 3})
    >>> sd.popitem(index=-1)
    ('c', 3)
    >>> from rankedcollections import RankedSet
    >>> ss = RankedSet('abracadabra')
    >>> ss
    RankedSet(['a', 'b', 'c', 'd', 'r'])
    >>> ss.bisect_left('c')
    2


:copyright: (c) 2014-2024 by Grant Jenks.
:license: Apache 2.0, see LICENSE for more details.

"""

from .rankeddict import (
    RankedDict,
    RankedItemsView,
    RankedKeysView,
    RankedValuesView,
)
from .rankedlist import RankedKeyList, RankedList
from .rankedset import RankedSet

__all__ = [
    'RankedList',
    'RankedKeyList',
    'RankedDict',
    'RankedKeysView',
    'RankedItemsView',
    'RankedValuesView',
    'RankedSet',
    'is_keyed',
]

__title__ = 'rankedcollections'
__version__ = '0.2.0'
__author__ = 'Grant Jenks'
__license__ = 'Apache 2.0'
__copyright__ = '2014-2024, Grant Jenks'


def is_keyed(collection):
    """Return whether a ranked collection uses an ordering key.

    In typed code, a true result exposes the collection's key-only methods
    while preserving the types of its elements, mapping keys, and values.
    """
    if isinstance(collection, RankedList) and not isinstance(collection, RankedKeyList):
        return False
    return collection.key is not None
