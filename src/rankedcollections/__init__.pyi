from collections.abc import Callable, Iterable, Iterator
from typing import TypeGuard, TypeVar, overload, type_check_only

from .rankeddict import RankedDict as RankedDict
from .rankeddict import RankedItemsView as RankedItemsView
from .rankeddict import RankedKeysView as RankedKeysView
from .rankeddict import RankedValuesView as RankedValuesView
from .rankedlist import RankedKeyList as RankedKeyList
from .rankedlist import RankedList as RankedList
from .rankedset import RankedSet as RankedSet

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
__title__: str
__version__: str
__author__: str
__license__: str
__copyright__: str

_T = TypeVar('_T')
_K = TypeVar('_K')
_V = TypeVar('_V')

# Instance-bound methods enabled by a non-None ordering key. These private
# classes describe a refinement of the existing concrete runtime types.
@type_check_only
class _KeyedRanges:
    def bisect_key_left(self, key: object) -> int: ...
    def bisect_key_right(self, key: object) -> int: ...
    bisect_key = bisect_key_right
    def count_key_range(
        self,
        minimum: object = None,
        maximum: object = None,
        inclusive: Iterable[bool] = (True, True),
    ) -> int: ...

@type_check_only
class _KeyedRankedSet(RankedSet[_T], _KeyedRanges):
    @property
    def key(self) -> Callable[[_T], object]: ...
    def irange_key(
        self,
        min_key: object = None,
        max_key: object = None,
        inclusive: tuple[bool, bool] = (True, True),
        reverse: bool = False,
    ) -> Iterator[_T]: ...

@type_check_only
class _KeyedRankedDict(RankedDict[_K, _V], _KeyedRanges):
    @property
    def key(self) -> Callable[[_K], object]: ...
    def irange_key(
        self,
        min_key: object = None,
        max_key: object = None,
        inclusive: tuple[bool, bool] = (True, True),
        reverse: bool = False,
    ) -> Iterator[_K]: ...

@overload
def is_keyed(collection: RankedList[_T]) -> TypeGuard[RankedKeyList[_T]]: ...
@overload
def is_keyed(collection: RankedSet[_T]) -> TypeGuard[_KeyedRankedSet[_T]]: ...
@overload
def is_keyed(collection: RankedDict[_K, _V]) -> TypeGuard[_KeyedRankedDict[_K, _V]]: ...
