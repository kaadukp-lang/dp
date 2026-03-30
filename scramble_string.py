import sys
from functools import lru_cache


def main():
	lines = [line.strip() for line in sys.stdin.readlines() if line.strip()]
	if len(lines) < 2:
		return

	first = lines[0]
	second = lines[1]
	if len(first) != len(second):
		print(0)
		return

	@lru_cache(maxsize=None)
	def is_scramble(left_a, left_b, length):
		part_a = first[left_a:left_a + length]
		part_b = second[left_b:left_b + length]

		if part_a == part_b:
			return True
		if sorted(part_a) != sorted(part_b):
			return False

		for split in range(1, length):
			if is_scramble(left_a, left_b, split) and is_scramble(left_a + split, left_b + split, length - split):
				return True
			if is_scramble(left_a, left_b + length - split, split) and is_scramble(left_a + split, left_b, length - split):
				return True
		return False

	print(1 if is_scramble(0, 0, len(first)) else 0)


if __name__ == "__main__":
	main()
