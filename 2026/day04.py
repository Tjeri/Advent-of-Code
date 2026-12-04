from collections import Counter

from aoc.input import read_input


def minimize_printer(line: str) -> int:
    counter = Counter(line)
    del counter['?']
    if len(counter) <= 1:
        return 1
    for i in range(len(counter), len(line) + 1):
        used: set[int] = set()
        for char in counter:
            positions = get_positions(line, char, i)
            if positions & used:
                break
            used |= positions
        else:
            return i
    return len(line)

def get_positions(line: str, char: str, mod: int) -> set[int]:
    result = set()
    for i, c in enumerate(line):
        if c == char:
            result.add(i % mod)
    return result


_lines = read_input(True)
print(f'Part 1: {sum(minimize_printer(_line) for _line in _lines)}')
print(f'Part 2: {minimize_printer("".join(_lines))}')
