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
        begin: int = self.start - 1
        buffer: str = self.seed
        while len(buffer) < begin + self.length:
            buffer += buffer[step : 2 * step + 1][::-1]
            step += 1
        return buffer[begin : begin + self.length]

    def generate_by_backtracking(self) -> str:
        begin: int = self.start - 1
        return "".join(
            self._backtrack_char_at(index) for index in range(begin, begin + self.length)
        )

    def _backtrack_char_at(self, pos: int) -> str:
        while pos >= len(self.seed):
            # Find moved and reversed block for current position
            block: int = self._get_block_of(pos)
            start: int = self._get_start_of_block(block)

            # Find position of latest moved character
            pos = 2 * block - (pos - start)

            # Example with "abc":
            # position:  0  1  2 | 3 | 4  5 | 6  7  8 | 9  10 11 12 | ...
            # char:      a  b  c | a | c  b | c  a  c | c  b  c  a  | ...
            # block:      seed   | 0 |  1   |    2    |     3       | ...

        return self.seed[pos]

    def _get_block_of(self, pos: int) -> int:
        block: int = 0
        start: int = len(self.seed)
        while pos >= start + block + 1:
            block += 1
            start += block
        return block

    def _get_start_of_block(self, block: int) -> int:
        return len(self.seed) + block * (block + 1) // 2
