from dataclasses import dataclass


@dataclass
class Equation:
    result: int
    operands: list[int]

    @classmethod
    def from_str(cls, line: str) -> "Equation":
        result, operands = line.split(": ", 1)
        return cls(int(result), list(map(int, operands.split())))

    def is_solvable(self, with_concat: bool = False) -> bool:
        stack: set[int] = {self.operands[0]}

        # Calc once for each next operand
        for operand in self.operands[1:]:
            new_stack: set[int] = set()
            new_stack.update(t + operand for t in stack)
            new_stack.update(t * operand for t in stack)
            if with_concat:
                new_stack.update(int(str(t) + str(operand), 10) for t in stack)

            # Discard anything exceeding the target result
            stack = set(filter(lambda result: result <= self.result, new_stack))

            # Nothing left? Stop here
            if not stack:
                return False

        # Result reachable from calculated values?
        return self.result in stack
