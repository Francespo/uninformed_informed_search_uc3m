from __future__ import annotations
import heapq
from node import Node


class Open:
	"""A min-heap storing (priority, Node) pairs."""

	def __init__(self):
		self._heap: list[tuple[float, Node]] = []

	def push(self, priority: float, node: Node) -> None:
		heapq.heappush(self._heap, (priority, node))

	def pop(self) -> Node:
		return heapq.heappop(self._heap)[1]

	def is_empty(self) -> bool:
		return len(self._heap) == 0

	def __len__(self) -> int:
		return len(self._heap)