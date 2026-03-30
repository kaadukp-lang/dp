import sys


def main():
	lines = [line.strip() for line in sys.stdin.readlines() if line.strip()]
	if len(lines) < 2:
		return

	coins = list(map(int, lines[0].split()))
	cash = int(lines[1])
	inf = 10 ** 18
	dp = [inf] * (cash + 1)
	dp[0] = 0

	for amount in range(1, cash + 1):
		best = inf
		for coin in coins:
			if coin <= amount and dp[amount - coin] + 1 < best:
				best = dp[amount - coin] + 1
		dp[amount] = best

	print(-1 if dp[cash] >= inf else dp[cash])


if __name__ == "__main__":
	main()
