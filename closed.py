from __future__ import annotations
from state import State


class Closed:
	"""A hash set of States."""

	def __init__(self):
		self._items: set[State] = set()

	def add(self, state: State) -> None:
		self._items.add(state)

	def contains(self, state: State) -> bool:
		return state in self._items

	def __contains__(self, state: State) -> bool:
		return state in self._items

	def __len__(self) -> int:
		return len(self._items)
