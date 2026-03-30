import sys


def main():
	lines = [line.strip() for line in sys.stdin.readlines() if line.strip()]
	if len(lines) < 3:
		return

	first = lines[0]
	second = lines[1]
	target = lines[2]

	if len(first) + len(second) != len(target):
		print(0)
		return

	rows = len(first)
	cols = len(second)
	dp = [[False] * (cols + 1) for _ in range(rows + 1)]
	dp[0][0] = True

	for i in range(rows + 1):
		for j in range(cols + 1):
			if not dp[i][j]:
				continue
			if i < rows and first[i] == target[i + j]:
				dp[i + 1][j] = True
			if j < cols and second[j] == target[i + j]:
				dp[i][j + 1] = True

	print(1 if dp[rows][cols] else 0)


if __name__ == "__main__":
	main()
