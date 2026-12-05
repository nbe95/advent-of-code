class Barcode:

    instr_set: set[str] = set("roygbv")

    def __init__(self, code: str) -> None:
        self.code: str = code

    def check_instr(self, instruction: str) -> bool:
        if not instruction:
            return False

        if len(instruction) > len(self.code):
            raise ValueError("Instruction is longer than barcode to match.")

        expanded: str = self._expand_instruction(instruction)
        for index in range(len(self.code)):
            if self.code[index] == "?":
                continue
            if self.code[index] != expanded[index]:
                return False
        return True

    def _expand_instruction(self, instruction: str) -> str:
        l: int = len(self.code)
        return (instruction * (l // len(instruction) + 1))[:l]

    def get_len_of_shortest_instr(self) -> int:
        to_be_checked: set[str] = {""}
        while not any(self.check_instr(i) for i in to_be_checked):
            to_be_checked = {i + c for i in to_be_checked for c in Barcode.instr_set}
        return len(to_be_checked.pop())
