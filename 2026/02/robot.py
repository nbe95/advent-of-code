class Robot:

    def __init__(self, pattern: str) -> None:
        self._pattern: str = pattern
        self._pattern_double: str = pattern * 2
        self._position: int = 0

    def _get_distance(self, target: str) -> int:
        index: int = self._pattern_double.find(target, self._position + 1)
        if index < 0:
            raise LookupError(f"Unable to reach target '{target}' in pattern '{self._pattern}'.")
        return index - self._position

    def move_to(self, target: str) -> int:
        steps_ahead: int = self._get_distance(target)
        self._position += steps_ahead
        self._position %= len(self._pattern)
        return steps_ahead

    def travel(self, path: str) -> int:
        return sum(self.move_to(target) for target in path)

    def travel_with_longest_path(self, path: str) -> tuple[int, str]:
        path_left: str = path
        path_taken: str = ""
        total_distance: int = 0

        while len(path_left) > 0:
            best_option: str = max(set(path_left), key=self._get_distance)
            total_distance += self.move_to(best_option)
            path_taken += best_option

            index: int = path_left.find(best_option)
            if index < 0:
                raise LookupError(
                    f"Something went very wrong: Cannot find '{best_option}' in path '{path_left}'."
                )
            path_left = path_left[:index] + path_left[index + 1 :]

        return total_distance, path_taken
