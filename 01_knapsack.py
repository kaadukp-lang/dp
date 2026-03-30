import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n = data[0]
	capacity = data[1]
	profits = data[2:2 + n]
	weights = data[2 + n:2 + 2 * n]

	dp = [0] * (capacity + 1)
	for index in range(n):
		weight = weights[index]
		profit = profits[index]
		for current in range(capacity, weight - 1, -1):
			candidate = dp[current - weight] + profit
			if candidate > dp[current]:
				dp[current] = candidate

	print(dp[capacity])


if __name__ == "__main__":
	main()
