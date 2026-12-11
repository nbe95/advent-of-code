from dataclasses import dataclass

from range import Range


@dataclass(frozen=True)
class Instruction:
    operator: str
    operand: int
    cond_operator: str | None
    cond_operand: int | None

    @classmethod
    def parse(cls, instruction: str) -> "Instruction":
        parts: list[str] = instruction.split()
        return cls(
            operator=parts[3],
            operand=int(parts[4]) if parts[3] == "+" else int(parts[2]),
            cond_operator=parts[-2] if "if" in parts else None,
            cond_operand=int(parts[-1]) if "if" in parts else None,
        )

    @property
    def has_condition(self) -> bool:
        return self.cond_operand is not None and self.cond_operator is not None

    def matches_condition(self, value: int) -> bool:
        if not self.has_condition:
            return True
        assert self.cond_operand is not None

        match self.cond_operator:
            case "<":
                return value < self.cond_operand
            case ">":
                return value > self.cond_operand
        raise ValueError(f"Got an invalid conditional operator '{self.cond_operator}'.")

    def calculate(self, value: int) -> int:
        if not self.matches_condition(value):
            return value

        match self.operator:
            case "+":
                return self.operand + value
            case "-":
                return self.operand - value
        raise ValueError(f"Got an invalid operator '{self.operator}'.")

    def calculate_reverse(self, possible_ranges: list[Range]) -> list[Range]:
        # Tracking distinct numbers is pointless here, because number of possible inputs grows
        # exponentially. Thus, keep tracking ranges and calculate them in reverse direction.
        result: list[Range] = []

        for rng in possible_ranges:
            if rng.is_empty():
                continue

            # Without condition: operation always happened, so always invert
            if not self.has_condition:
                inverted: Range = self._invert_range(rng)
                if not inverted.is_empty():
                    result.append(inverted)

            # With condition: two possible paths
            # Path A: condition was met → operation happened → invert
            # Path B: condition was not met → operation didn't happen → keep unchanged
            else:
                inverted = self._invert_range(rng)

                condition_met = self._filter_by_condition(inverted, True)
                if not condition_met.is_empty():
                    result.append(condition_met)

                condition_not_met = self._filter_by_condition(rng, False)
                if not condition_not_met.is_empty():
                    result.append(condition_not_met)

        return Range.merge(result)

    def _invert_range(self, rng: Range) -> Range:
        match self.operator:
            case "+":
                # output = input + operand -> input = output - operand
                return Range(rng.begin - self.operand, rng.end - self.operand)
            case "-":
                # output = operand - input -> input = operand - output
                return Range(self.operand - rng.end, self.operand - rng.begin)

        raise ValueError(f"Invalid operator: {self.operator}")

    def _filter_by_condition(self, rng: Range, met: bool = True) -> Range:
        if not self.has_condition or rng.is_empty():
            return rng
        assert self.cond_operand is not None

        match self.cond_operator:
            case "<":
                if met:
                    return Range(rng.begin, min(rng.end, self.cond_operand - 1))
                return Range(max(rng.begin, self.cond_operand), rng.end)
            case ">":
                if met:
                    return Range(max(rng.begin, self.cond_operand + 1), rng.end)
                return Range(rng.begin, min(rng.end, self.cond_operand))

        raise ValueError(f"Invalid conditional: {self.cond_operand}")


def run_instructions(target: int, instruction_list: list[str]) -> int:
    acc: int = target
    for instr in instruction_list:
        acc = Instruction.parse(instr).calculate(acc)
    return acc


def backtrack_inputs(target: int, instruction_list: list[str]) -> int:
    possible_ranges: list[Range] = [Range(target, target)]
    for instr in reversed(instruction_list):
        possible_ranges = Instruction.parse(instr).calculate_reverse(possible_ranges)

    return sum(rng.size() for rng in possible_ranges)
