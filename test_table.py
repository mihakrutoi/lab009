from table import row_sum, column_sums, diagonal_pattern, transform

assert row_sum([[1, 2, 3], [4, 5, 6]]) == [6, 15]
assert column_sums([[1, 2, 3], [4, 5, 6]]) == [5, 7, 9]
assert row_sum([[7]]) == [7]
assert column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]
assert row_sum([[1], [-1], [0]]) == [1, -1, 0]
assert column_sums([[1], [-1], [0]]) == [0]
assert row_sum([[]]) == [0]
assert column_sums([[]]) == []
print(transform([[]]))
assert transform([]) == []
assert diagonal_pattern(3) == [[0, 1, 1], [2, 0, 1], [2, 2, 0]]
assert transform([[-2, 0, 3], [4, -5, 6]]) == [[-2, 0, 4], [4, -4, 6]]
print("Проверки пройдены")