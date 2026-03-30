import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n, m = data[0], data[1]
	arr_a = data[2:2 + n]
	arr_b = data[2 + n:2 + n + m]
	arr_c = data[2 + n + m:2 + n + 2 * m]

	max_value = max(max(arr_a, default=0), max(arr_b, default=0), 1)
	inf = 10 ** 18
	best_cost_for_b = [inf] * (max_value + 2)

	for b, c in zip(arr_b, arr_c):
		if c < best_cost_for_b[b]:
			best_cost_for_b[b] = c

	suffix_min = [inf] * (max_value + 3)
	for value in range(max_value, 0, -1):
		suffix_min[value] = min(best_cost_for_b[value], suffix_min[value + 1])

	memo = {}

	def evaluate(x):
		if x in memo:
			return memo[x]
		answer = inf
		k = 1
		while k <= x:
			threshold = (x + k - 1) // k
			coeff = suffix_min[threshold]
			if coeff < inf:
				candidate = k * coeff
				if candidate < answer:
					answer = candidate
			if threshold == 1:
				break
			last = (x - 1) // (threshold - 1)
			k = last + 1
		memo[x] = answer
		return answer

	total = 0
	for value in arr_a:
		total += evaluate(value)

	print(total)


if __name__ == "__main__":
	main()
