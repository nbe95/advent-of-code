from dataclasses import dataclass


@dataclass
class Report:
    levels: list[int]

    @classmethod
    def from_str(cls, line: str) -> "Report":
        return Report(list(map(int, line.split())))

    def _get_diff_list(self) -> list[int]:
        return [self.levels[i - 1] - self.levels[i] for i in range(1, len(self.levels))]

    @property
    def is_safe(self) -> bool:
        diff: list[int] = self._get_diff_list()
        return all(1 <= abs(d) <= 3 for d in diff) and (
            all(d < 0 for d in diff) or all(d > 0 for d in diff)
        )

    @property
    def is_safe_with_exception(self) -> bool:
        if self.is_safe:
            return True

        for index in range(len(self.levels)):
            reduced: list[int] = self.levels[:]
            reduced.pop(index)
            if Report(reduced).is_safe:
                return True
        return False
