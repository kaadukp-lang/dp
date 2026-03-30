import sys
from collections import deque


class Node:
	def __init__(self, value):
		self.value = value
		self.left = None
		self.right = None


def build_tree(tokens):
	if not tokens:
		return None
	if tokens[-1] == "-1":
		tokens = tokens[:-1]
	if not tokens:
		return None

	def is_null(token):
		lower = token.lower()
		return lower in {"null", "n", "none"}

	if is_null(tokens[0]):
		return None

	root = Node(int(tokens[0]))
	queue = deque([root])
	index = 1

	while queue and index < len(tokens):
		node = queue.popleft()
		if index < len(tokens) and not is_null(tokens[index]):
			node.left = Node(int(tokens[index]))
			queue.append(node.left)
		index += 1
		if index < len(tokens) and not is_null(tokens[index]):
			node.right = Node(int(tokens[index]))
			queue.append(node.right)
		index += 1

	return root


def main():
	tokens = sys.stdin.read().split()
	root = build_tree(tokens)
	if root is None:
		return

	best = [-10 ** 18]

	def dfs(node):
		if node is None:
			return -10 ** 18
		if node.left is None and node.right is None:
			return node.value

		left = dfs(node.left)
		right = dfs(node.right)

		if node.left is not None and node.right is not None:
			total = left + right + node.value
			if total > best[0]:
				best[0] = total
			return max(left, right) + node.value

		if node.left is not None:
			return left + node.value
		return right + node.value

	root_to_leaf = dfs(root)
	if best[0] == -10 ** 18:
		print(root_to_leaf)
	else:
		print(best[0])


if __name__ == "__main__":
	main()
