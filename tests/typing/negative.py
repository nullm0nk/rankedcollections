from rankedcollections import RankedDict, RankedList, RankedSet

numbers = RankedList([1, 2])
bad: str = numbers[0]  # E: assignment
numbers.add('x')  # E: arg-type
numbers.count_range('x', 3)  # E: arg-type

values = RankedSet([1, 2])
values.add('x')  # E: arg-type
values.count_key_range(1, 2)  # E: attr-defined

mapping = RankedDict({1: 'x'})
mapping['a'] = 'x'  # E: index
mapping[1] = 3  # E: assignment
mapping.count_range('x', 'y')  # E: arg-type arg-type
mapping.irange_key(1, 2)  # E: attr-defined
numbers.rank_bounds('x')  # E: arg-type
