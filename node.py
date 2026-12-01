from __future__ import annotations
from base_state import BaseState


class Node:
	"""Search node wrapping a BaseState with g, h, f = g + h, and parent pointer."""

	def __init__(self, state: BaseState, g: float = 0.0, parent: Node | None = None, h: float = 0.0):
		self.state = state
		self.g = g
		self.parent = parent
		self.h = h
		self.f = g + h

	def __lt__(self, other: Node) -> bool:
		return (self.f, self.g) < (other.f, other.g)

	def __eq__(self, other) -> bool:
		if not isinstance(other, Node):
			return False
		return self.state == other.state

	def __hash__(self) -> int:
		return hash(self.state)
