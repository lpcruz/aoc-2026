import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from input_parser import parse_lines

COLORS = "roygbv"

def part1(program: str) -> int:
    current = 0  # Starts at 'r'
    total_distance = 0

    for color in program:
        target = COLORS.index(color)
        distance = (target - current) % 6
        if distance == 0:
            distance = 6

        total_distance += distance
        current = target

    return total_distance

def part2(program: str) -> int:
    counts = {color: program.count(color) for color in COLORS}
    current = 0  # Starts at 'r'
    total_distance = 0

    for _ in range(len(program)):
        for distance in range(6, 0, -1):
            target = (current + distance) % 6
            color = COLORS[target]
            if counts[color] > 0:
                counts[color] -= 1
                total_distance += distance
                current = target
                break

    return total_distance

if __name__ == "__main__":
    lines = parse_lines(Path(__file__).parent / "input.txt")
    program = "".join(lines)
    print("Part 1:", part1(program))
    print("Part 2:", part2(program))
