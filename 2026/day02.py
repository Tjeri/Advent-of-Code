from aoc.input import read_input


repeat = 'oygbvr'

def next_waypoint():
    while True:
        yield from repeat


def reorder(program: str) -> str:
    result = ''
    for char in reversed(repeat):
        result += program.count(char) * char
    return result


def find_distance(program: str) -> int:
    generator = next_waypoint()

    result = 0
    for char in program:
        while True:
            next_char = next(generator)
            result += 1
            if char == next_char:
                break
    return result



_lines = read_input(True)
print(f'Part 1: {find_distance(_lines[0])}')
print(f'Part 2: {find_distance(reorder(_lines[0]))}')