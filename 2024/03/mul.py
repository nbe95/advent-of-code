import math
import re


def multiply(memory: str) -> int:
    regex: re.Pattern[str] = re.compile(r"mul\((\d+),(\d+)\)")
    factors: list[tuple[int, ...]] = [
        tuple(map(int, match.groups())) for match in regex.finditer(memory)
    ]
    return sum(math.prod(f) for f in factors)


def filter_conditionals(memory: str) -> str:
    regex: re.Pattern[str] = re.compile(r"don't\(\).+?(?:do\(\)|$)", re.DOTALL)
    while match := regex.search(memory):
        memory = memory[: match.start()] + memory[match.end() :]
    return memory
