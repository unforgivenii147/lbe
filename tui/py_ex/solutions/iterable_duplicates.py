def has_duplicates(iterable):
    return len(iterable) != len(set(iterable))


assert has_duplicates("pip")
assert not has_duplicates(range(4))
assert has_duplicates([3, 2, 3.0])
assert not has_duplicates({3.14, 5, 3, 2, 1})
assert has_duplicates((("a", 2), 3, ("b",), ("a", 2)))

print("all tests passed")
