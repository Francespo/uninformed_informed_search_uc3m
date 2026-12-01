from __future__ import annotations
from node import Node


class Closed:
	"""Closed list implemented as a hash set of Node objects."""

	def __init__(self):
		self._items: set[Node] = set()

	def add(self, node: Node) -> None:
		self._items.add(node)

	def contains(self, node: Node) -> bool:
		return node in self._items

	def __contains__(self, node: Node) -> bool:
		return node in self._items

	def __len__(self) -> int:
		return len(self._items)
