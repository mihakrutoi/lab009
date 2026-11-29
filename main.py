from table import row_sum, column_sums, diagonal_pattern, transform

rows = int(input("Количество строк: "))
columns = int(input("Количество столбцов: "))
matrix = []
for _ in range(rows):
    row = [int(part) for part in input("Строка таблицы: ").split()]
    while len(row) != columns:
        print(f"Нужно ровно {columns} чисел")
        row = [int(part) for part in input("Повторите строку: ").split()]
    matrix.append(row)

print(f"Суммы строк: {row_sum(matrix)}")
print(f"Суммы колонн: {column_sums(matrix)}")

result3 = diagonal_pattern(int(input("Введите размер таблицы (размер >= 0): ")))
for line in result3:
    print(*line)

for line in matrix:
    print(*line)

table_transformed = transform(matrix)
for line in table_transformed:
    print(*line)
