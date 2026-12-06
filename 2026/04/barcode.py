class Barcode:

    instr_set: set[str] = set("roygbv")

    def __init__(self, code: str) -> None:
        self.code: str = code

    def check_instr(self, instruction: str) -> bool:
        if not instruction:
            return False

        if len(instruction) > len(self.code):
            raise ValueError("Instruction is longer than barcode to match.")

        expanded: str = self._expand_instr(instruction)
        for index, _ in enumerate(self.code):
            if self.code[index] == "?":
                continue
            if self.code[index] != expanded[index]:
                return False
        return True

    def _expand_instr(self, instruction: str) -> str:
        l: int = len(self.code)
        return (instruction * (l // len(instruction) + 1))[:l]

    def get_min_instr_length(self) -> int:
        to_be_checked: set[str] = {""}
        while not any(self.check_instr(i) for i in to_be_checked):
            to_be_checked = {i + c for i in to_be_checked for c in Barcode.instr_set}
        return len(to_be_checked.pop())

    def get_min_instr_length_for_long_code(self) -> int:
        # Idea: Trying every single combination is not feasible. Instead, let's break the code down
        # into smaller groups of the length we want to find. Then check if a repetitive instruction
        # will match all groups, i.e. the entire code.

        def _index_matches_every_group(groups: list[str], index: int) -> bool:
            # For each index, every group's character must be equal or '?', i.e. a set over all must
            # contain at most one letter
            characters: set[str] = {g[index] for g in groups if index < len(g)} - {"?"}
            return len(characters) <= 1

        length: int = 1
        while length < len(self.code):
            groups: list[str] = [
                self.code[i : i + length] for i in range(0, len(self.code), length)
            ]
            if all(_index_matches_every_group(groups, index) for index in range(length)):
                return length
            length += 1

        # No abbreviation possible!?
        return len(self.code)
