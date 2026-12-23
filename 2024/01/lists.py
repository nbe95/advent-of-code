def parse_input(text: str) -> tuple[list[int], list[int]]:
    right: list[int] = []
    left: list[int] = []
    for line in text.splitlines():
        r, l = map(int, line.split())
        right.append(r)
        left.append(l)
    return right, left


def calc_distance_apart(left: list[int], right: list[int]) -> int:
    return sum(abs(l - r) for l, r in zip(sorted(left), sorted(right)))


def calc_similarity_score(left: list[int], right: list[int]) -> int:
    return sum(n * right.count(n) for n in left)
