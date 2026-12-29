def parse_input(line: str) -> list[int]:
    return list(map(int, line.split()))


def blink(number) -> list[int]:
    # Case 1: 0 -> 1
    if number == 0:
        return [1]

    # Case 2: 5678 -> 56, 78
    num_str: str = str(number)
    length: int = len(num_str)
    if length % 2 == 0:
        return [int(n) for n in (num_str[: length // 2], num_str[length // 2 :])]

    # Case 3: n -> n * 2024
    return [number * 2024]


def blink_brute_force(numbers: list[int], times: int = 1) -> list[int]:
    result: list[int] = list(numbers)
    for _ in range(times):
        result = [new for number in result for new in blink(number)]
    return result


def blink_with_cache(numbers: list[int], times: int = 1) -> int:
    cache: dict[int, list[int]] = {}  # stone x produces stones y, z after blinking once
    current_level: dict[int, int] = {  # currently given stones with id and count
        number: numbers.count(number) for number in set(numbers)
    }

    for _ in range(times):
        next_level: dict[int, int] = {}
        for number, count in current_level.items():
            # Not yet calculated?
            if number not in cache:
                cache[number] = blink(number)

            # Fill next level's count
            for resulting in cache[number]:
                next_level[resulting] = next_level.get(resulting, 0) + count

        current_level = next_level

    # Only return number of resulting stones (since we can't keep the entire list/order in memory)
    return sum(current_level.values())
