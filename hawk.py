import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	rows, cols = data[0], data[1]
	values = data[2:2 + rows * cols]
	grid = [values[i * cols:(i + 1) * cols] for i in range(rows)]

	row_sum = [sum(row) for row in grid]
	col_sum = [0] * cols
	for col in range(cols):
		total = 0
		for row in range(rows):
			total += grid[row][col]
		col_sum[col] = total

	best_value = -1
	best_row = 0
	best_col = 0
	for row in range(rows):
		for col in range(cols):
			attacked = row_sum[row] + col_sum[col] - 2 * grid[row][col]
			if attacked > best_value:
				best_value = attacked
				best_row = row
				best_col = col

	print(best_row + 1, best_col + 1)


if __name__ == "__main__":
	main()
