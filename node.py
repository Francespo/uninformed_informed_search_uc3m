from __future__ import annotations
from base_state import BaseState


class Node:
	"""Search node wrapping a BaseState with path cost g, heuristic h, and parent pointer."""

	def __init__(self, state: BaseState, g: float = 0.0, parent: Node | None = None, h: float = 0.0):
		self.state = state
		self.g = g
		self.parent = parent
		self.h = h

	def __lt__(self, other: Node) -> bool:
		return self.g < other.g

	def reconstruct_path(self) -> list[BaseState]:
		"""Return the list of states from the root to this node."""
		states: list[BaseState] = []
		curr: Node | None = self
		while curr is not None:
			states.append(curr.state)
			curr = curr.parent
		states.reverse()
		return states
