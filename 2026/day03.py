from aoc.input import read_input


def parse_map(forest_map: list[str]) -> set[tuple[int, int]]:
    result = set()
    for y, line in enumerate(forest_map):
        for x, char in enumerate(line):
            if char == "#":
                result.add((x, y))
    return result

def iterate_map(width: int, height: int, trees: set[tuple[int, int]]) -> tuple[int, int]:
    part1 = 0
    part2 = 0
    for y in range(height - 1):
        for x in range(width - 1):
            if (x, y) in trees:
                part1 += part1_2(width, height,trees, x, y)
                part2 += part2_2(width, height, trees, x, y)
    return part1, part2

def part1_2(width: int, height: int, trees: set[tuple[int, int]], x: int, y: int) -> int:
    result = 0
    for i in range(1, min(height - y, width - x)):
        if (x + i, y) in trees and (x, y + i) in trees and (x + i, y + i) in trees:
            result += 1
    return result

def part2_2(width: int, height: int, trees: set[tuple[int, int]], x: int, y: int) -> int:
    result = 0
    for i in range(1, max(height - y, width - x)):
        for j in range(i):
            if (x + i - j, y + j) in trees and (x - j, y + i - j) in trees and (x - 2 * j + i, y + i) in trees:
                result += 1
    return result


_lines = read_input(True)
_trees = parse_map(_lines)
_part1, _part2 = iterate_map(len(_lines[0]), len(_lines), _trees)
print(f'Part 1: {_part1}')
print(f'Part 2: {_part2}')
