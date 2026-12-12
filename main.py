import os


def corridor_search(grid, start, end, stride):
    cells = bytearray(grid)
    cells[start] = 35
    queue = [start]
    index = 0
    distance = 0
    while index < len(queue):
        stop = len(queue)
        distance += 1
        while index < stop:
            cell = queue[index]
            index += 1
            for neighbor in (cell - 1, cell + 1, cell - stride, cell + stride):
                if 0 <= neighbor < len(cells) and cells[neighbor] != 35:
                    if neighbor == end:
                        return distance
                    cells[neighbor] = 35
                    queue.append(neighbor)
    return -1


def solve(data):
    lines = data.splitlines()
    count = int(lines[0])
    line = 1
    answers = []
    translation = bytes.maketrans(b'#.SE', b'0111')
    for _ in range(count):
        rows, cols = map(int, lines[line].split())
        line += 1
        grid = b'#' + b'##'.join(lines[line:line + rows]) + b'#'
        line += rows
        size = len(grid)
        start_index = grid.index(b'S')
        end_index = grid.index(b'E')
        start = 1 << (size - 1 - start_index)
        end = 1 << (size - 1 - end_index)
        open_cells = int(grid.translate(translation), 2)
        stride = cols + 2
        left = start
        right = end
        seen_left = start
        seen_right = end
        distance = 0
        while left and right:
            if left.bit_count() > right.bit_count():
                left, right = right, left
                seen_left, seen_right = seen_right, seen_left
            left = ((left << 1) | (left >> 1) | (left << stride) | (left >> stride)) & open_cells & ~seen_left
            distance += 1
            if left & seen_right:
                answers.append(str(distance))
                break
            seen_left |= left
            if distance == 64 and left.bit_count() + right.bit_count() <= 8:
                answers.append(str(corridor_search(grid, start_index, end_index, stride)))
                break
        else:
            answers.append('-1')
    return '\n'.join(answers) + '\n'


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as source:
        result = solve(source.read())
    with open('/output/' + name[:-3] + '.out', 'w') as target:
        target.write(result)


if __name__ == '__main__':
    main()
