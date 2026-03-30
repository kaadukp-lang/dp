import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 3:
		return

	n = data[0]
	arr = data[1:1 + n]
	k = data[1 + n]

	total = sum(arr)
	if k <= 0 or k > n or total % k != 0:
		print("Not possible")
		return

	target = total // k
	arr.sort(reverse=True)
	if arr[0] > target:
		print("Not possible")
		return

	buckets = [0] * k

	def backtrack(index):
		if index == n:
			return True

		value = arr[index]
		for bucket in range(k):
			if buckets[bucket] + value > target:
				continue
			buckets[bucket] += value
			if backtrack(index + 1):
				return True
			buckets[bucket] -= value
			if buckets[bucket] == 0:
				break
		return False

	print("Possible" if backtrack(0) else "Not possible")


if __name__ == "__main__":
	main()
