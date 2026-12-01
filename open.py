from __future__ import annotations
import heapq
from node import Node


class Open:
	"""A min-heap storing Node objects ordered by Node.f."""

	def __init__(self):
		self._heap: list[Node] = []

	def push(self, node: Node) -> None:
		heapq.heappush(self._heap, node)

	def pop(self) -> Node:
		return heapq.heappop(self._heap)

	def is_empty(self) -> bool:
		return len(self._heap) == 0

	def __len__(self) -> int:
		return len(self._heap)
