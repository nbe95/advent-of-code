def expand_disk_map(dense: str) -> list[str]:
    result: list[str] = []

    is_file: bool = True
    latest_id: int = 0
    for char in dense:
        fill: str = "."
        if is_file:
            fill = str(latest_id)
            latest_id += 1
        result.extend([fill] * int(char))
        is_file = not is_file
    return result


def move_upfront(expanded: list[str]) -> list[str]:
    while True:
        first_dot: int = expanded.index(".")
        last_number: int = max(index for index, value in enumerate(expanded) if value.isdigit())

        # Correctly aligned?
        if first_dot > last_number:
            return expanded

        # Swap first dot with last number
        expanded[first_dot], expanded[last_number] = expanded[last_number], expanded[first_dot]


def calc_checksum(moved: list[str]) -> int:
    return sum(index * int(value, 10) for index, value in enumerate(moved) if value.isdigit())
