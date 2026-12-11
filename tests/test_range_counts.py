import itertools

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from rankedcollections import RankedDict, RankedKeyList, RankedList, RankedSet, is_keyed


def reverse_bucket(value):
    return -(value // 3)


FACTORIES = [
    lambda values: RankedList(values),
    lambda values: RankedKeyList(values, key=reverse_bucket),
    lambda values: RankedSet(values),
    lambda values: RankedSet(values, key=reverse_bucket),
    lambda values: RankedDict(dict.fromkeys(values)),
    lambda values: RankedDict(reverse_bucket, dict.fromkeys(values)),
]


@pytest.mark.parametrize('factory', FACTORIES)
@settings(max_examples=60)
@given(
    st.lists(st.integers(-12, 12), max_size=45),
    st.one_of(st.none(), st.integers(-15, 15)),
    st.one_of(st.none(), st.integers(-15, 15)),
)
def test_range_count_models(factory, values, minimum, maximum):
    ranked = factory(values)
    key = ranked.key or (lambda value: value)
    reference = values if isinstance(ranked, RankedList) else set(values)
    lower = key(minimum) if minimum is not None else None
    upper = key(maximum) if maximum is not None else None
    for include_minimum, include_maximum in itertools.product((True, False), repeat=2):
        bounds = (include_minimum, include_maximum)
        expected = sum(
            (
                lower is None
                or lower < key(value)
                or (include_minimum and lower == key(value))
            )
            and (
                upper is None
                or key(value) < upper
                or (include_maximum and key(value) == upper)
            )
            for value in reference
        )
        assert ranked.count_range(minimum, maximum, bounds) == expected
        start, stop = ranked.rank_bounds(minimum, maximum, bounds)
        assert 0 <= start <= stop <= len(ranked)
        assert start == sum(
            lower is not None
            and (key(value) < lower or (not include_minimum and key(value) == lower))
            for value in reference
        )
        assert stop - start == expected
        assert list(ranked.islice(start, stop)) == list(
            ranked.irange(minimum, maximum, bounds)
        )
        assert is_keyed(ranked) == (ranked.key is not None)
        if ranked.key is None:
            assert not hasattr(ranked, 'count_key_range')
        else:
            assert ranked.count_key_range(lower, upper, bounds) == expected
            assert sum(1 for _ in ranked.irange_key(lower, upper, bounds)) == expected


@pytest.mark.parametrize('factory', FACTORIES)
@pytest.mark.parametrize(
    ('inclusive', 'error'),
    [
        ((True,), ValueError),
        ((True, False, True), ValueError),
        ((1, True), TypeError),
        (None, TypeError),
    ],
)
def test_invalid_inclusivity(factory, inclusive, error):
    ranked = factory([])
    with pytest.raises(error, match='inclusive'):
        ranked.count_range(inclusive=inclusive)
    with pytest.raises(error, match='inclusive'):
        ranked.rank_bounds(inclusive=inclusive)
    if ranked.key is not None:
        with pytest.raises(error, match='inclusive'):
            ranked.count_key_range(inclusive=inclusive)


def test_count_never_traverses_matches():
    class NoTraversal(RankedList):
        def __iter__(self):
            raise AssertionError('iteration')

        def _islice(self, *args, **kwargs):
            raise AssertionError('range traversal')

        def __getitem__(self, index):
            raise AssertionError('indexing or slicing')

    ranked = NoTraversal(range(20_000))
    assert ranked.count_range(2_000, 18_000) == 16_001
    assert ranked.count_range(18_000, 2_000) == 0
    assert ranked.count_range() == 20_000
    assert ranked.rank_bounds(2_000, 18_000) == (2_000, 18_001)
    assert ranked.rank_bounds(18_000, 2_000) == (18_000, 18_000)
    assert ranked.rank_bounds() == (0, 20_000)


def test_open_bounds_never_call_key():
    seen = []

    def key(value):
        seen.append(value)
        return -value

    ranked = RankedKeyList([1, 2, 3], key=key)
    seen.clear()
    assert ranked.count_range(maximum=2) == 2
    assert seen == [2]
    assert ranked.count_key_range(-3, -1) == 3
    assert seen == [2]


@pytest.mark.parametrize('factory', FACTORIES)
@settings(max_examples=30)
@given(st.lists(st.tuples(st.booleans(), st.integers(-15, 15)), max_size=55))
def test_mutation_model(factory, steps):
    ranked = factory([])
    ranked._reset(4)
    model = []
    key = ranked.key or (lambda value: value)
    for add, value in [
        *((True, x) for x in range(18)),
        *steps,
        *((False, x) for x in range(18)),
    ]:
        if isinstance(ranked, RankedDict):
            keys, values, items = ranked.keys(), ranked.values(), ranked.items()
            if add:
                ranked[value] = str(value)
            else:
                ranked.pop(value, None)
        elif add:
            ranked.add(value)
        else:
            ranked.discard(value)

        if add and (isinstance(ranked, RankedList) or value not in model):
            model.append(value)
        elif not add and value in model:
            model.remove(value)

        ordered = list(ranked)
        assert sorted(ordered) == sorted(model)
        assert list(map(key, ordered)) == sorted(map(key, model))
        if ordered:
            assert list(ranked.islice(-3)) == ordered[-3:]
            if isinstance(ranked, RankedDict):
                assert ranked.peekitem(-1) == (keys[-1], values[-1]) == items[-1]
                assert keys[:] == ordered
                assert items[:] == [(x, str(x)) for x in ordered]
            else:
                assert ranked[-1] == ordered[-1]
                assert ranked[::-2] == ordered[::-2]
        assert ranked.count_range(value, value) == sum(
            key(x) == key(value) for x in model
        )
        start, stop = ranked.rank_bounds(value, value)
        assert ordered[start:stop] == [x for x in ordered if key(x) == key(value)]
        ranked._check()


def test_is_keyed_distinguishes_a_keyed_list_from_a_custom_key_property():
    class KeyPropertyList(RankedList):
        key = staticmethod(abs)

    assert is_keyed(RankedList(key=abs))
    assert is_keyed(RankedKeyList())
    assert not is_keyed(KeyPropertyList())
