from pathlib import Path
from collections import deque
import re

def press_button(display: str, button: str) -> str:
    ### Single button application ###    
    # Every instruction is seperate function that needs to operate on the input
    ## [A] - Displays value when pressed if == 0. Pushing it second time appends input at the end of "stirng? list?"
    ## [*A] - Multipules currently visible input by pressed button.
    ## [/A] - Divides currently visible input by pressed button rounded down.
    ## [A->B] - Replaces all instances of A with B [0->8] - Would change value to 8 so == [108] == [808]
    ## [oct] - would change the the value to oct so 123 -> 173 -> 255
    ## [bksp] - when pressed removes the rightmost digit displayed. If theres only one digit it becomes 0

    inner = button.strip()
    if inner.startswith("[") and inner.endswith("]"):
        inner = inner[1:-1].strip()

    if inner.isdigit():
        return inner if display == "0" else display + inner

    if inner.startswith("*"):
        factor = int(inner[1:])
        return str(int(display) * factor)

    if inner.startswith("/"):
        divisor = int(inner[1:])
        return str(int(display) // divisor)

    if "->" in inner:
        old, new = inner.split("->", 1)
        replaced = display.replace(old.strip(), new.strip())
        return replaced if replaced else "0"

    if inner == "oct":
        val = int(display)
        if val < 0:
            return "-" + oct(abs(val))[2:]
        return oct(val)[2:]

    if inner == "bksp":
        if len(display) <= 1 or display == "0":
            return "0"
        return display[:-1]

    raise ValueError(f"Unsupported button: {button!r}")

#TODO
# Extract all bracketed buttons tokesn from input
def parse_buttons():
    return None

#TODO
# Addition of 3 highest numbers from the parsed input at most 3 button pressess
def reachable_numbers():
    return None

def main() -> None:

    input_path = Path(__file__).resolve().parent / "input.txt"
    raw_input = input_path.read_text(encoding="utf-8")
    buttons = parse_buttons(raw_input)

    reachable = reachable_numbers(buttons, max_presses = 3)
    print(f"Buttons ({len(buttons)}): {buttons}")
    print(f"Distinct reachable numbers: {len(reachable)}")
    print(f"Sum of reachable numbers: {sum(reachable)}")
    

if __name__ == "__main__":
    main()


# print(grid)