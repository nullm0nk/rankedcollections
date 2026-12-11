"""Run the same deterministic workloads against two import roots."""

import argparse
import importlib
import json
import random
import statistics
import sys
import time
from functools import partial


def timer(operation, repeats=7):
    durations = []
    for _ in range(repeats):
        run = operation()
        start = time.perf_counter()
        run()
        durations.append(time.perf_counter() - start)
    return {'median_s': statistics.median(durations), 'samples_s': durations}


def workload(factory, kind, keyed, values, probes, operation):
    order = (lambda value: -value) if keyed else None
    if kind == 'mapping':
        collection = factory(order, dict.fromkeys(values, 0))
        actions = {
            'insert': lambda: [collection.__setitem__(x, 0) for x in probes],
            'remove': lambda: [collection.pop(x) for x in values],
            'index': lambda: [collection.peekitem(x) for x in range(len(probes))],
        }
    else:
        collection = factory(values, key=order)
        actions = {
            'insert': lambda: [collection.add(x) for x in probes],
            'remove': lambda: [collection.remove(x) for x in values],
            'index': lambda: [collection[x] for x in range(len(probes))],
        }
    actions.update(
        lookup=lambda: [x in collection for x in probes],
        bisect=lambda: [collection.bisect_left(x) for x in probes],
        iterate=lambda: list(collection),
    )
    return actions[operation]


def paired_lookup():
    """Alternate equivalent lookups in one process to investigate timing noise."""
    from sortedcontainers import SortedDict

    from rankedcollections import RankedDict

    randomizer = random.Random(443)
    values = randomizer.sample(range(90_000), 30_000)
    probes = randomizer.sample(range(120_000), 5_000)
    mappings = [cls(dict.fromkeys(values, 0)) for cls in (SortedDict, RankedDict)]
    assert mappings[0].__contains__ == dict.__contains__.__get__(mappings[0])
    assert mappings[1].__contains__ == dict.__contains__.__get__(mappings[1])
    samples = [[], []]
    for trial in range(52):
        for index in (trial % 2, (trial + 1) % 2):
            mapping = mappings[index]
            start = time.perf_counter()
            for _ in range(10):
                matches = [value in mapping for value in probes]
            elapsed = time.perf_counter() - start
            if trial >= 2:
                samples[index].append(elapsed)
            assert any(matches)
    print(
        json.dumps(
            {
                name: {'median_s': statistics.median(durations), 'samples_s': durations}
                for name, durations in zip(
                    ('upstream', 'candidate'), samples, strict=True
                )
            },
            indent=2,
        )
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        'package', choices=['rankedcollections', 'sortedcontainers', 'paired-lookup']
    )
    args = parser.parse_args()
    if args.package == 'paired-lookup':
        paired_lookup()
        return
    library = importlib.import_module(args.package)
    prefix = 'Ranked' if args.package == 'rankedcollections' else 'Sorted'
    results = {'python': sys.version, 'module': library.__file__, 'workloads': {}}
    for size in (2_000, 30_000):
        randomizer = random.Random(443)
        values = randomizer.sample(range(size * 3), size)
        probes = randomizer.sample(range(size * 4), min(size, 5_000))
        for kind, suffix in [('list', 'List'), ('set', 'Set'), ('mapping', 'Dict')]:
            factory = getattr(library, prefix + suffix)
            for keyed in (False, True):
                for op in ('insert', 'remove', 'index', 'lookup', 'bisect', 'iterate'):
                    label = f'{size}/{kind}/keyed={keyed}/{op}'
                    results['workloads'][label] = timer(
                        partial(workload, factory, kind, keyed, values, probes, op)
                    )
    if prefix == 'Ranked':
        collection = library.RankedList(range(300_000))
        bounds = (30_000, 230_000)
        assert collection.count_range(*bounds) == sum(
            1 for _ in collection.irange(*bounds)
        )
        results['large_range'] = {
            'count': timer(
                lambda: lambda: [collection.count_range(*bounds) for _ in range(100)]
            ),
            'iterator': timer(
                lambda: (
                    lambda: [
                        sum(1 for _ in collection.irange(*bounds)) for _ in range(100)
                    ]
                )
            ),
        }
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
