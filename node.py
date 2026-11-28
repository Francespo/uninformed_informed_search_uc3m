from __future__ import annotations
from state import State


class Node:
	"""Search node wrapping a State with path cost g and parent pointer.
	WILL ALSO CONTAIN H"""

	def __init__(self, state: State, g: float, parent: Node | None, h: float = 0.0):
		self.state = state
		self.g = g
		self.parent = parent
		self.h = h

	def __lt__(self, other: Node) -> bool:
		return self.g < other.g

	def reconstruct_path(self) -> list[str]:
		"""Return the list of IATA codes from the root to this node."""
		path = []
		curr = self
		while curr is not None:
			path.append(curr.state.c_iata)
			curr = curr.parent
		path.reverse()
		return path
