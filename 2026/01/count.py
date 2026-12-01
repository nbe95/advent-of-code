from collections import Counter


def count_most_common(numbers: list[int], n: int) -> list[int]:
    return [num for num, _ in Counter(numbers).most_common(n)]


def count_least_common(numbers: list[int], n: int) -> list[int]:
    return [num for num, _ in reversed(Counter(numbers).most_common()[-n:])]
