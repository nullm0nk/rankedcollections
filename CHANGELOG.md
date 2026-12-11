# Changelog

## 0.2.0 (release candidate)

- Adds `rank_bounds()` to return the start and exclusive stop positions of a range for slicing and pagination.
- Adds `is_keyed()` so typed callers can access key-only methods after checking the collection.
- Updates the PyPI quickstart to use `pip install rankedcollections`.

## 0.1.0

- Introduces the `rankedcollections` namespace and independently named collections and views.
- Adds range counts backed by existing bisection and positional index operations.
- Bundles generic consumer typing and supports runtime generic subscription.
- Updates package metadata, development tools, CI and documentation.
