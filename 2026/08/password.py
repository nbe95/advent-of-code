from dataclasses import dataclass


@dataclass
class Password:

    seed: str
    start: int
    length: int

    @classmethod
    def from_input(cls, lines: list[str]) -> "Password":
        seed: str = ""
        start = length = 0
        for line in lines:
            key, value = line.strip().split(": ")
            match key:
                case "Seed":
                    seed = value
                case "Password start":
                    start = int(value)
                case "Password length":
                    length = int(value)
        return cls(seed, start, length)

    def generate(self) -> str:
        step: int = 0
        start: int = self.start - 1
        buffer: str = self.seed
        while len(buffer) < start + self.length:
            append: str = buffer[step : 2 * step + 1][::-1]
            buffer += append
            step += 1
        return buffer[start : start + self.length]
