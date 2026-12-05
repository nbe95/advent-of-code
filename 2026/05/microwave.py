from itertools import product


class FancyMicrowave:

    def __init__(self, start_value: int = 0, max_digits: int = 4) -> None:
        self._value: int = start_value
        self._max_value: int = 10**max_digits - 1

    @property
    def value(self) -> int:
        return self._value

    def _set_value(self, new_value: int) -> bool:
        if new_value > self._max_value:
            return False
        self._value = new_value
        return True

    def _append(self, operand: int) -> None:
        self._set_value(self._value * 10 + operand)

    def _backspace(self) -> None:
        self._set_value(self._value // 10)

    def _multiply(self, operand: int) -> None:
        self._set_value(self._value * operand)

    def _divide(self, operand: int) -> None:
        self._set_value(self._value // operand)

    def _substitute(self, this: int, by: int) -> None:
        self._set_value(int(str(self._value).replace(str(this), str(by))))

    def _to_octal(self) -> None:
        self._set_value(int(oct(self._value)[2:]))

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

    @staticmethod
    def parse_buttons(line: str) -> set[str]:
        return {b[1:-1] for b in line.split() if b}

    @staticmethod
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

    @staticmethod
    def get_all_possible_numbers(buttons: set[str], start: int = 0) -> set[int]:
        results: set[int] = {start}
        numbers_to_check: list[int] = [start]

        while numbers_to_check:
            number: int = numbers_to_check.pop()
            for next_button in buttons:
                value: int = FancyMicrowave(number).press(next_button).value
                if value not in results:
                    results.add(value)
                    numbers_to_check.append(value)
        return results
