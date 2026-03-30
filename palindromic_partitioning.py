import sys


def main():
	s = sys.stdin.read().strip()
	if not s:
		return

	n = len(s)
	count = 0

	for center in range(n):
		left = center
		right = center
		while left >= 0 and right < n and s[left] == s[right]:
			if right - left + 1 >= 2:
				count += 1
			left -= 1
			right += 1

		left = center
		right = center + 1
		while left >= 0 and right < n and s[left] == s[right]:
			if right - left + 1 >= 2:
				count += 1
			left -= 1
			right += 1

	print(count)


if __name__ == "__main__":
	main()
