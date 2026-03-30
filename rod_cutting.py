import sys
from functools import lru_cache


def better(seq_a, seq_b):
	if seq_b is None:
		return True
	return seq_a < seq_b


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	length = data[0]
	cut_count = data[1]
	cuts = sorted(data[2:2 + cut_count])
	points = [0] + cuts + [length]

	@lru_cache(maxsize=None)
	def solve(left, right):
		if right - left <= 1:
			return 0, ()

		best_cost = 10 ** 18
		best_seq = None
		segment_cost = points[right] - points[left]

		for mid in range(left + 1, right):
			left_cost, left_seq = solve(left, mid)
			right_cost, right_seq = solve(mid, right)
			total_cost = segment_cost + left_cost + right_cost
			sequence = (points[mid],) + left_seq + right_seq

			if total_cost < best_cost or (total_cost == best_cost and better(sequence, best_seq)):
				best_cost = total_cost
				best_seq = sequence

		return best_cost, best_seq

	_, answer = solve(0, len(points) - 1)
	print(" ".join(map(str, answer)))


if __name__ == "__main__":
	main()
