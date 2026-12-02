class WaypointPattern:

    def __init__(self, pattern: str) -> None:
        self._pattern: str = pattern
        self._position: int = 0

    def move_to_next(self, color: str) -> int:
        target: int = (self._pattern * 2).find(color, self._position + 1)
        if target < 0:
            raise LookupError(f"Unable to reach target '{color}' in pattern '{self._pattern}'.")

        steps_ahead: int = target - self._position
        self._position += steps_ahead
        self._position %= len(self._pattern)
        return steps_ahead

    def travel(self, path: str) -> int:
        return sum(self.move_to_next(target) for target in path)
