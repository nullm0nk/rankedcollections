from collections.abc import (
    Callable,
    ItemsView,
    Iterable,
    Iterator,
    KeysView,
    Mapping,
    Sequence,
    ValuesView,
)
from typing import Self, TypeVar, overload

from _typeshed import SupportsKeysAndGetItem

from .rankedlist import _Inclusive
from .rankedset import RankedSet

_K = TypeVar('_K')
_V = TypeVar('_V')
_D = TypeVar('_D')
_K2 = TypeVar('_K2')
_V2 = TypeVar('_V2')

class RankedDict(dict[_K, _V]):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self: RankedDict[str, _V], **kwargs: _V) -> None: ...
    @overload
    def __init__(
        self, data: SupportsKeysAndGetItem[_K, _V] | Iterable[tuple[_K, _V]], /
    ) -> None: ...
    @overload
    def __init__(
        self: RankedDict[str, _V],
        data: SupportsKeysAndGetItem[str, _V] | Iterable[tuple[str, _V]],
        /,
        **kwargs: _V,
    ) -> None: ...
    @overload
    def __init__(
        self,
        order: Callable[[_K], object] | None,
        data: SupportsKeysAndGetItem[_K, _V] | Iterable[tuple[_K, _V]] = ...,
        /,
    ) -> None: ...
    @overload
    def __init__(
        self: RankedDict[str, _V],
        order: Callable[[str], object] | None,
        data: SupportsKeysAndGetItem[str, _V] | Iterable[tuple[str, _V]] = ...,
        /,
        **kwargs: _V,
    ) -> None: ...
    @property
    def key(self) -> Callable[[_K], object] | None: ...
    @property
    def iloc(self) -> RankedKeysView[_K]: ...
    def __iter__(self) -> Iterator[_K]: ...
    def __reversed__(self) -> Iterator[_K]: ...
    def keys(self) -> RankedKeysView[_K]: ...  # type: ignore[override]
    def items(self) -> RankedItemsView[_K, _V]: ...  # type: ignore[override]
    def values(self) -> RankedValuesView[_V]: ...  # type: ignore[override]
    def popitem(self, index: int = -1) -> tuple[_K, _V]: ...
    def peekitem(self, index: int = -1) -> tuple[_K, _V]: ...
    @overload
    def pop(self, key: _K) -> _V: ...
    @overload
    def pop(self, key: _K, default: _D) -> _V | _D: ...
    @overload
    def setdefault(self, key: _K, default: _V) -> _V: ...
    @overload
    def setdefault(
        self: RankedDict[_K, _V | None], key: _K, default: None = None
    ) -> _V | None: ...
    def copy(self) -> Self: ...
    __copy__ = copy
    @overload
    @classmethod
    def fromkeys(
        cls, iterable: Iterable[_K2], value: None = None
    ) -> RankedDict[_K2, None]: ...
    @overload
    @classmethod
    def fromkeys(cls, iterable: Iterable[_K2], value: _V2) -> RankedDict[_K2, _V2]: ...
    @overload
    def update(
        self, data: SupportsKeysAndGetItem[_K, _V] | Iterable[tuple[_K, _V]], /
    ) -> None: ...
    @overload
    def update(
        self: RankedDict[str, _V],
        data: SupportsKeysAndGetItem[str, _V] | Iterable[tuple[str, _V]] = ...,
        /,
        **kwargs: _V,
    ) -> None: ...
    @overload
    def update(self) -> None: ...
    def __or__(self, other: Mapping[_K2, _V2]) -> RankedDict[_K | _K2, _V | _V2]: ...
    def __ror__(self, other: Mapping[_K2, _V2]) -> RankedDict[_K | _K2, _V | _V2]: ...
    def __ior__(  # type: ignore[override,misc]
        self, other: SupportsKeysAndGetItem[_K, _V] | Iterable[tuple[_K, _V]]
    ) -> Self: ...
    def index(
        self, value: _K, start: int | None = None, stop: int | None = None
    ) -> int: ...
    def bisect_left(self, value: _K) -> int: ...
    def bisect_right(self, value: _K) -> int: ...
    bisect = bisect_right
    def islice(
        self, start: int | None = None, stop: int | None = None, reverse: bool = False
    ) -> Iterator[_K]: ...
    def irange(
        self,
        minimum: _K | None = None,
        maximum: _K | None = None,
        inclusive: _Inclusive = (True, True),
        reverse: bool = False,
    ) -> Iterator[_K]: ...
    def count_range(
        self,
        minimum: _K | None = None,
        maximum: _K | None = None,
        inclusive: Iterable[bool] = (True, True),
    ) -> int: ...
    def rank_bounds(
        self,
        minimum: _K | None = None,
        maximum: _K | None = None,
        inclusive: Iterable[bool] = (True, True),
    ) -> tuple[int, int]: ...

class RankedKeysView(KeysView[_K], Sequence[_K]):
    def __init__(self, mapping: RankedDict[_K, _V]) -> None: ...
    @overload
    def __getitem__(self, index: int) -> _K: ...
    @overload
    def __getitem__(self, index: slice) -> list[_K]: ...
    def __delitem__(self, index: int | slice) -> None: ...
    def __and__(self, other: Iterable[object]) -> RankedSet[_K]: ...  # type: ignore[override]
    __rand__ = __and__  # type: ignore[assignment]
    def __sub__(self, other: Iterable[object]) -> RankedSet[_K]: ...  # type: ignore[override]
    def __rsub__(self, other: Iterable[_K2]) -> RankedSet[_K2]: ...  # type: ignore[override]
    def __or__(self, other: Iterable[_K2]) -> RankedSet[_K | _K2]: ...  # type: ignore[override]
    __ror__ = __or__  # type: ignore[assignment]
    def __xor__(self, other: Iterable[_K2]) -> RankedSet[_K | _K2]: ...  # type: ignore[override]
    __rxor__ = __xor__  # type: ignore[assignment]

class RankedItemsView(ItemsView[_K, _V], Sequence[tuple[_K, _V]]):
    def __contains__(self, value: object, /) -> bool: ...
    def __init__(self, mapping: RankedDict[_K, _V]) -> None: ...
    @overload
    def __getitem__(self, index: int) -> tuple[_K, _V]: ...
    @overload
    def __getitem__(self, index: slice) -> list[tuple[_K, _V]]: ...
    def __delitem__(self, index: int | slice) -> None: ...
    def __and__(self, other: Iterable[object]) -> RankedSet[tuple[_K, _V]]: ...  # type: ignore[override]
    __rand__ = __and__  # type: ignore[assignment]
    def __sub__(self, other: Iterable[object]) -> RankedSet[tuple[_K, _V]]: ...  # type: ignore[override]
    def __rsub__(self, other: Iterable[_D]) -> RankedSet[_D]: ...  # type: ignore[override]
    def __or__(self, other: Iterable[_D]) -> RankedSet[tuple[_K, _V] | _D]: ...  # type: ignore[override]
    __ror__ = __or__  # type: ignore[assignment]
    def __xor__(self, other: Iterable[_D]) -> RankedSet[tuple[_K, _V] | _D]: ...  # type: ignore[override]
    __rxor__ = __xor__  # type: ignore[assignment]

class RankedValuesView(ValuesView[_V], Sequence[_V]):
    def __init__(self, mapping: RankedDict[_K, _V]) -> None: ...
    @overload
    def __getitem__(self, index: int) -> _V: ...
    @overload
    def __getitem__(self, index: slice) -> list[_V]: ...
    def __delitem__(self, index: int | slice) -> None: ...
