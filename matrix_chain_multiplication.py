import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n = data[0]
	dims = data[1:1 + n]
	if len(dims) < 2:
		print(0)
		return

	matrix_count = len(dims) - 1
	dp = [[0] * matrix_count for _ in range(matrix_count)]

	for length in range(2, matrix_count + 1):
		for left in range(matrix_count - length + 1):
			right = left + length - 1
			best = 10 ** 18
			for split in range(left, right):
				cost = (
					dp[left][split]
					+ dp[split + 1][right]
					+ dims[left] * dims[split + 1] * dims[right + 1]
				)
				if cost < best:
					best = cost
			dp[left][right] = best

	print(dp[0][matrix_count - 1])


if __name__ == "__main__":
	main()
