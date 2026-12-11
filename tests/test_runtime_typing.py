from copy import copy, deepcopy
from operator import neg
from pickle import dumps, loads
from typing import get_origin

import pytest

from rankedcollections import (
    RankedDict,
    RankedItemsView,
    RankedKeyList,
    RankedKeysView,
    RankedList,
    RankedSet,
    RankedValuesView,
)


def test_runtime_generics():
    for alias, origin in [
        (RankedList[int], RankedList),
        (RankedKeyList[int], RankedKeyList),
        (RankedSet[int], RankedSet),
        (RankedDict[int, str], RankedDict),
        (RankedKeysView[int], RankedKeysView),
        (RankedItemsView[int, str], RankedItemsView),
        (RankedValuesView[str], RankedValuesView),
    ]:
        assert get_origin(alias) is origin


@pytest.mark.parametrize(
    'collection',
    [
        RankedList([1, 2, 2]),
        RankedList([1, 2, 2], key=neg),
        RankedSet([1, 2, 2]),
        RankedSet([1, 2, 2], key=neg),
        RankedDict({1: 'one', 2: 'two'}),
        RankedDict(neg, {1: 'one', 2: 'two'}),
    ],
)
def test_new_namespace_round_trip(collection):
    payload = dumps(collection)
    assert b'rankedcollections' in payload
    for result in (copy(collection), deepcopy(collection), loads(payload)):
        assert result is not collection
        assert type(result) is type(collection)
        assert result == collection
        assert list(result) == list(collection)
        assert result.key is collection.key
        assert result.count_range() == len(collection)
