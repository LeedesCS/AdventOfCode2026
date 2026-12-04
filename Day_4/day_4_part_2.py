from pathlib import Path

def min_instructions(barcode: str) -> int:
    n = len(barcode)
    for p in range(1, n + 1):
        valid = True
        for r in range(p):
            known = {ch for ch in barcode[r::p] if ch != "?"}
            if len(known) > 1:
                valid = False
                break
        if valid:
            return p
    return n

def solve(barcode: list[str]) -> int:
    return sum(min_instructions(line) for line in barcodes)

if __name__ == "__main__":
    input_path = Path(__file__).resolve().parent / "input.txt"
    barcodes = [
        line.strip()
        for line in input_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    giant_barcode = "".join(barcodes)
    print("Part 2:", min_instructions(giant_barcode))

print("Line count:", len(barcodes))
print("First 3 lines:", barcodes[:3])