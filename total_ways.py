import sys


def main():
	lines = [line.strip() for line in sys.stdin.readlines() if line.strip()]
	if len(lines) < 2:
		return

	coins = list(map(int, lines[0].split()))
	cash = int(lines[1])

	dp = [0] * (cash + 1)
	dp[0] = 1
	for coin in coins:
		for amount in range(coin, cash + 1):
			dp[amount] += dp[amount - coin]

	print(dp[cash])


if __name__ == "__main__":
	main()
