from collections import Counter


def count_most_often(numbers: list[int], n: int) -> list[int]:
    return [num for num, _ in Counter(numbers).most_common(n)]
