"""Exact rank checks for pairs of small Kronecker blocks."""

from fractions import Fraction
from itertools import product


def block(index, left):
    if left:
        return index + 1, index, lambda row, col, shift: int(row == col + shift)
    return index, index + 1, lambda row, col, shift: int(col == row + shift)


def rank(matrix):
    basis = {}
    for row in matrix:
        reduced = list(map(Fraction, row))
        for pivot, entry in enumerate(reduced):
            if not entry:
                continue
            if pivot not in basis:
                basis[pivot] = [val / entry for val in reduced]
                break
            reduced = [val - entry * ref for val, ref in zip(reduced, basis[pivot])]
    return len(basis)


def tensor_rank(first, second):
    rows_first, cols_first, entry_first = first
    rows_second, cols_second, entry_second = second
    return rank(
        [sum(entry_first(row_first, col_first, shift)
             * entry_second(row_second, col_second, shift) for shift in (0, 1))
         for col_first, col_second in product(range(cols_first), range(cols_second))]
        for row_first, row_second in product(range(rows_first), range(rows_second))
    )


def direct_sum(*blocks):
    total_rows = sum(rows for rows, _, _ in blocks)
    total_cols = sum(cols for _, cols, _ in blocks)

    def entry(row, col, shift):
        for rows, cols, coefficient in blocks:
            if 0 <= row < rows and 0 <= col < cols:
                return coefficient(row, col, shift)
            row -= rows
            col -= cols
        return 0

    return total_rows, total_cols, entry


def transpose(block_data):
    rows, cols, entry = block_data
    return cols, rows, lambda row, col, shift: entry(col, row, shift)


def main():
    for first, second, left_first, left_second in product(range(6), range(6), (False, True), (False, True)):
        pair = block(first, left_first), block(second, left_second)
        before = tensor_rank(*pair)
        after = tensor_rank(transpose(pair[0]), pair[1])
        base = first * second
        increment = min(first, second)
        if left_first == left_second:
            expected = base, base + increment
        else:
            expected = base + increment, base
        if (before, after) != expected:
            raise ValueError((first, second, left_first, left_second, before, after, expected))
    print('Block rank formula: 144 oriented block pairs (indices 0 through 5).')

    regular = (2, 2, lambda row, col, shift: int(row == col if shift == 0 else (row, col) == (0, 1)))
    right = block(1, False)
    left = block(1, True)
    examples = [
        (direct_sum(right, right, block(0, True)), right, (2, 4)),
        (direct_sum(left, left, block(0, False)), left, (2, 4)),
        (direct_sum(right, left), block(4, False), (9, 9)),
        (direct_sum(right, regular), right, (3, 4)),
    ]
    for first, second, expected in examples:
        computed = tensor_rank(first, second), tensor_rank(transpose(first), second)
        if computed != expected:
            raise ValueError((computed, expected))
    print('Direct-sum examples (rank before, rank after): (2, 4), (2, 4), (9, 9), (3, 4).')


    def unit_pair(width):
        return 2, width, lambda i, j, t: int(i == 0 and j == t)

    for d, flip, expected in [(2, False, (1, 2)), (3, False, (1, 2)), (2, True, (2, 1))]:
        a, b = unit_pair(d), unit_pair(2)
        if flip:
            b = transpose(b)
        actual = tensor_rank(a, b), tensor_rank(transpose(a), b)
        if actual != expected:
            raise ValueError((d, flip, actual))
    print("Matrix-unit examples: (1, 2), (1, 2), (2, 1).")
    for r, s in product(range(1, 6), repeat=2):
        a = direct_sum(block(r, False), block(s, True))
        change = tensor_rank(transpose(a), a) - tensor_rank(a, a)
        if change != abs(r - s):
            raise ValueError((r, s, change))
    print("Self-pair rank change for R_r + L_s: |r-s| in 25 cases (1 to 5).")


if __name__ == '__main__':
    main()
