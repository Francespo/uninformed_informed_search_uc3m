from __future__ import annotations
from base_state import BaseState


class Closed:
	"""A hash set of States."""

	def __init__(self):
		self._items: set[BaseState] = set()

	def add(self, state: BaseState) -> None:
		self._items.add(state)

	def contains(self, state: BaseState) -> bool:
		return state in self._items

	def __contains__(self, state: BaseState) -> bool:
		return state in self._items

	def __len__(self) -> int:
		return len(self._items)
