def run_instructions(target: int, instruction_list: list[str]) -> int:
    acc: int = target
    for instruction in instruction_list:
        parts: list[str] = instruction.split()

        # First, evaluate condition if present
        if "if" in parts:
            cond_operator: str = parts[-2]
            cond_operand: int = int(parts[-1])

            condition: bool = False
            match cond_operator:
                case "<":
                    condition = acc < cond_operand
                case ">":
                    condition = acc > cond_operand
                case _:
                    raise ValueError(f"Got an invalid operand in condition of '{instruction}'.")

            if not condition:
                continue

        # Parse and run operation on acc register
        operator: str = parts[3]
        operand: int = int(parts[4]) if operator == "+" else int(parts[2])
        match operator:
            case "+":
                acc = operand + acc
            case "-":
                acc = operand - acc
            case _:
                raise ValueError(f"Got an invalid operand in instruction '{instruction}'.")

    return acc
