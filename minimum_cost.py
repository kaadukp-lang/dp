import sys


def main():
	lines = [line.strip() for line in sys.stdin.readlines() if line.strip()]
	if len(lines) < 5:
		return

	n = int(lines[0])
	m = int(lines[1])
	source = lines[2]
	target = lines[3]
	costs = list(map(int, lines[4].split()))

	inf = 10 ** 18
	dp = [inf] * (m + 1)
	dp[0] = 0

	for i in range(n):
		next_dp = [inf] * (m + 1)
		for matched in range(m):
			if dp[matched] >= inf:
				continue
			if dp[matched] + costs[i] < next_dp[matched]:
				next_dp[matched] = dp[matched] + costs[i]
			new_matched = matched + 1 if source[i] == target[matched] else matched
			if new_matched < m and dp[matched] < next_dp[new_matched]:
				next_dp[new_matched] = dp[matched]
		dp = next_dp

	print(min(dp[:m]))


if __name__ == "__main__":
	main()
