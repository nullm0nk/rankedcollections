from typing import NamedTuple, assert_type

from rankedcollections import (
    RankedDict,
    RankedItemsView,
    RankedKeyList,
    RankedKeysView,
    RankedList,
    RankedSet,
    RankedValuesView,
    is_keyed,
)


class Record(NamedTuple):
    name: str
    priority: int


def priority(record: Record) -> int:
    return record.priority


numbers = RankedList([3, 1, 1])
assert_type(numbers, RankedList[int])
assert_type(numbers[0], int)
assert_type(numbers[:2], list[int])
assert_type(numbers.count_range(1, 3), int)

records = RankedKeyList([Record('first', 3)], key=priority)
assert_type(records, RankedKeyList[Record])
assert_type(records.copy()[0], Record)
assert_type(records.count_key_range(1, 4), int)
dynamic = RankedList(records, key=priority)
assert_type(dynamic, RankedList[Record])
if isinstance(dynamic, RankedKeyList):
    assert_type(dynamic.count_key_range(1, 4), int)

unique = RankedSet(['a', 'bb'], key=len)
assert_type(unique.copy(), RankedSet[str])
assert_type(unique.pop(0), str)

mapping = RankedDict(len, {'aa': 2, 'b': 1})
assert_type(mapping, RankedDict[str, int])
assert_type(mapping.peekitem(), tuple[str, int])
assert_type(mapping.keys(), RankedKeysView[str])
assert_type(mapping.keys() & {'b'}, RankedSet[str])
assert_type(mapping.items(), RankedItemsView[str, int])
assert_type(mapping.values(), RankedValuesView[int])
assert_type(mapping.values()[:], list[int])
assert_type(RankedDict.fromkeys([2, 1]), RankedDict[int, None])
empty = RankedDict[int, str]()
assert_type(empty, RankedDict[int, str])


assert_type(numbers.rank_bounds(1, 3), tuple[int, int])
assert_type(unique.rank_bounds('a', 'z'), tuple[int, int])
assert_type(mapping.rank_bounds('a', 'z'), tuple[int, int])

if is_keyed(unique):
    assert_type(unique.count_key_range(1, 3), int)
    assert_type(next(unique.irange_key(1, 3)), str)
    assert_type(unique.bisect_key(2), int)
    assert_type(unique[0], str)

if is_keyed(mapping):
    assert_type(mapping.count_key_range(1, 3), int)
    assert_type(next(mapping.irange_key(1, 3)), str)
    assert_type(mapping['aa'], int)
    assert_type(mapping.key('aa'), object)

if is_keyed(dynamic):
    assert_type(dynamic, RankedKeyList[Record])
    assert_type(dynamic.count_key_range(1, 4), int)
