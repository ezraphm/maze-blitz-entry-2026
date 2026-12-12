import os


def corridor_search(grid, start, end, stride):
    cells = bytearray(b'#' * stride + grid + b'#' * stride)
    start += stride
    end += stride
    cells[start] = 35
    queue = [start]
    append = queue.append
    index = 0
    distance = 0
    while index < len(queue):
        stop = len(queue)
        distance += 1
        while index < stop:
            cell = queue[index]
            index += 1
            neighbor = cell - 1
            if cells[neighbor] != 35:
                if neighbor == end:
                    return distance
                cells[neighbor] = 35
                append(neighbor)
            neighbor = cell + 1
            if cells[neighbor] != 35:
                if neighbor == end:
                    return distance
                cells[neighbor] = 35
                append(neighbor)
            neighbor = cell - stride
            if cells[neighbor] != 35:
                if neighbor == end:
                    return distance
                cells[neighbor] = 35
                append(neighbor)
            neighbor = cell + stride
            if cells[neighbor] != 35:
                if neighbor == end:
                    return distance
                cells[neighbor] = 35
                append(neighbor)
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
        stride = cols + 2
        sample_size = min(size, 256)
        if grid.count(b'#', 0, sample_size) * 6 < sample_size:
            sy, sx = divmod(start_index, stride)
            ey, ex = divmod(end_index, stride)
            lo, hi = sorted((sx, ex))
            top, bottom = sorted((sy, ey))
            if (
                b'#' not in grid[sy * stride + lo:sy * stride + hi + 1]
                and b'#' not in grid[top * stride + ex:(bottom + 1) * stride + ex:stride]
            ) or (
                b'#' not in grid[ey * stride + lo:ey * stride + hi + 1]
                and b'#' not in grid[top * stride + sx:(bottom + 1) * stride + sx:stride]
            ):
                answers.append(str(hi - lo + bottom - top))
                continue
        start = 1 << (size - 1 - start_index)
        end = 1 << (size - 1 - end_index)
        open_cells = int(grid.translate(translation), 2)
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
