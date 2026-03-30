import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	eggs = data[0]
	floors = data[1]
	if floors <= 1 or eggs <= 1:
		print(floors)
		return

	dp = [0] * (eggs + 1)
	moves = 0
	while dp[eggs] < floors:
		moves += 1
		for egg in range(eggs, 0, -1):
			dp[egg] = dp[egg] + dp[egg - 1] + 1

	print(moves)


if __name__ == "__main__":
	main()
