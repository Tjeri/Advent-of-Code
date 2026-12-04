from collections import Counter

from aoc.input import read_input

_lines = read_input(True)

counter = Counter()
for _line in _lines:
    counter[int(_line)] += 1
elements = [(key, value) for key, value in counter.items()]
elements.sort(key=lambda x: x[1], reverse=True)

part1 = 1
for key, value in elements[:3]:
    part1 *= key
print(f'Part 1: {part1}')

part2 = 1
for key, value in elements[-3:]:
    part2 *= key
print(f'Part 2: {part2}')