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
    result: list[str] = expanded[:]
    while True:
        first_dot: int = result.index(".")
        last_number: int = max(index for index, value in enumerate(result) if value.isdigit())

        # Correctly aligned?
        if first_dot > last_number:
            break

        # Swap first dot with last number
        result[first_dot], result[last_number] = result[last_number], result[first_dot]
    return result


def move_upfront_whole_files(expanded: list[str]) -> list[str]:
    result: list[str] = expanded[:]

    # Try to move each file ID in descending order
    biggest_id: int = max(int(file_id) for file_id in result if file_id.isdigit())
    for file_id_int in range(biggest_id, -1, -1):
        file_id: str = str(file_id_int)
        file_size: int = result.count(file_id)

        # Find first gap wide enough to fit this file
        current_pos: int = result.index(file_id)
        gap_index: int | None = None
        for index, value in enumerate(result[:current_pos]):
            if value != ".":
                continue

            if all(result[i] == "." for i in range(index, index + file_size)):
                gap_index = index
                break

        if gap_index is None:
            continue

        # Replace former location of file_id with gap
        result = [value if value != file_id else "." for value in result]

        # Insert at first matching gap
        for index in range(gap_index, gap_index + file_size):
            result[index] = file_id

    return result


def calc_checksum(moved: list[str]) -> int:
    return sum(index * int(value, 10) for index, value in enumerate(moved) if value.isdigit())
