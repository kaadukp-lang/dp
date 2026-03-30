import sys

MOD = 10 ** 9 + 7


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 3:
		return

	dice, faces, target = data[0], data[1], data[2]
	dp = [0] * (target + 1)
	dp[0] = 1

	for _ in range(dice):
		next_dp = [0] * (target + 1)
		for total in range(target + 1):
			if dp[total] == 0:
				continue
			limit = min(faces, target - total)
			for face in range(1, limit + 1):
				next_dp[total + face] = (next_dp[total + face] + dp[total]) % MOD
		dp = next_dp

	print(dp[target])


if __name__ == "__main__":
	main()
