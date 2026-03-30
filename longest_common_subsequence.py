import sys


def main():
	lines = [line.rstrip("\n") for line in sys.stdin.readlines() if line.strip()]
	if len(lines) < 2:
		return

	first = lines[0].strip()
	second = lines[1].strip()
	n = len(first)
	m = len(second)

	dp = [[0] * (m + 1) for _ in range(n + 1)]
	for i in range(1, n + 1):
		for j in range(1, m + 1):
			if first[i - 1] == second[j - 1]:
				dp[i][j] = dp[i - 1][j - 1] + 1
			else:
				dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

	print(dp[n][m])


if __name__ == "__main__":
	main()
