from dataclasses import dataclass


@dataclass(frozen=True)
class Range:
    begin: int
    end: int

    def is_empty(self) -> bool:
        return self.begin > self.end

    def size(self) -> int:
        return max(0, self.end - self.begin + 1)

    @staticmethod
    def merge(ranges: list["Range"]) -> list["Range"]:
        if not ranges:
            return []

        ranges = sorted(ranges, key=lambda x: x.begin)
        merged = [ranges[0]]

        for current in ranges[1:]:
            last = merged[-1]
            if current.begin <= last.end + 1:
                merged[-1] = Range(last.begin, max(last.end, current.end))
            else:
                merged.append(current)
        return merged
