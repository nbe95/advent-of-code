from itertools import product


class FancyMicrowave:

    def __init__(self, start_value: int = 0) -> None:
        self.value: int = start_value

    def _append(self, operand: int) -> None:
        self.value *= 10
        self.value += operand

    def _backspace(self) -> None:
        self.value //= 10

    def _multiply(self, operand: int) -> None:
        self.value *= operand

    def _divide(self, operand: int) -> None:
        self.value //= operand

    def _substitute(self, this: int, by: int) -> None:
        self.value = int(str(self.value).replace(str(this), str(by)))

    def _to_octal(self) -> None:
        self.value = int(oct(self.value)[2:])

    def press(self, button: str, times: int = 1) -> "FancyMicrowave":
        for _ in range(times):
            if button == "bksp":
                self._backspace()
            elif button == "oct":
                self._to_octal()
            elif button.startswith("*"):
                self._multiply(int(button[1:]))
            elif button.startswith("/"):
                self._divide(int(button[1:]))
            elif "->" in button:
                index = button.find("->")
                self._substitute(int(button[:index]), int(button[index + 2 :]))
            else:
                self._append(int(button))

        return self


def parse_buttons(line: str) -> set[str]:
    return {b[1:-1] for b in line.split() if b}


def get_possible_numbers(buttons: set[str], presses: int) -> set[int]:
    results: set[int] = set()

    # None = no button press
    for permutation in product(buttons.union((None,)), repeat=presses):
        m = FancyMicrowave()
        for button in permutation:
            if button:
                m.press(button)
        results.add(m.value)

    return results
