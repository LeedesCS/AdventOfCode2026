from collections import deque
from pathlib import Path
import re


def exceeds_four_digits(display: str) -> bool:
    """Returns True if the displayed value exceeds four digits (e.g., > 9999 or < -9999)."""
    digits_only = display[1:] if display.startswith("-") else display
    # Normalize leading zeros only if needed, though keeping digits_only checks character length
    if len(digits_only) > 4:
        return True
    try:
        return abs(int(display)) > 9999
    except ValueError:
        return True


def press_button_part2(display: str, button: str) -> str:
    """Applies a button, reverting to display if the result exceeds four digits."""
    inner = button.strip()
    if inner.startswith("[") and inner.endswith("]"):
        inner = inner[1:-1].strip()

    if inner.isdigit():
        candidate = inner if display == "0" else display + inner
    elif inner.startswith("*"):
        factor = int(inner[1:])
        candidate = str(int(display) * factor)
    elif inner.startswith("/"):
        divisor = int(inner[1:])
        candidate = str(int(display) // divisor)
    elif "->" in inner:
        old, new = inner.split("->", 1)
        replaced = display.replace(old.strip(), new.strip())
        candidate = replaced if replaced else "0"
    elif inner == "oct":
        val = int(display)
        candidate = ("-" + oct(abs(val))[2:]) if val < 0 else oct(val)[2:]
    elif inner == "bksp":
        candidate = "0" if (len(display) <= 1 or display == "0") else display[:-1]
    else:
        raise ValueError(f"Unsupported button: {button!r}")

    if exceeds_four_digits(candidate):
        return display
    return candidate


def parse_buttons(raw_text: str) -> list[str]:
    """Extracts all bracketed button tokens from raw input."""
    return re.findall(r"\[[^\]]+\]", raw_text)


def all_reachable_numbers(buttons: list[str]) -> set[int]:
    """Finds all distinct numbers reachable from '0' with no press limit under the 4-digit cap."""
    seen_values: set[int] = {0}
    visited_displays: set[str] = {"0"}
    queue: deque[str] = deque(["0"])

    while queue:
        current_display = queue.popleft()

        for button in buttons:
            next_display = press_button_part2(current_display, button)
            seen_values.add(int(next_display))

            if next_display not in visited_displays:
                visited_displays.add(next_display)
                queue.append(next_display)

    return seen_values


def main() -> None:
    # Example sanity check (expected sum: 35332647)
    example_buttons = parse_buttons("[9] [*9] [/2] [1->9] [oct] [bksp]")
    example_sum = sum(all_reachable_numbers(example_buttons))
    assert example_sum == 35332647, f"Expected 35332647, got {example_sum}"

    input_path = Path(__file__).resolve().parent / "input.txt"
    raw_input = input_path.read_text(encoding="utf-8")
    buttons = parse_buttons(raw_input)

    reachable = all_reachable_numbers(buttons)
    print(f"Distinct reachable numbers: {len(reachable)}")
    print(f"Sum of reachable numbers: {sum(reachable)}")


if __name__ == "__main__":
    main()