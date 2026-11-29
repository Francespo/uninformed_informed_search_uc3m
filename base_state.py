from __future__ import annotations
from abc import ABC, abstractmethod


class BaseState(ABC):
	"""Abstract base class defining the state-space for search algorithms."""

	@abstractmethod
	def children(self) -> list[tuple[BaseState, float]]:
		"""Return list of (next_state, step_cost) pairs reachable from this state."""

	@abstractmethod
	def is_goal(self, target: BaseState) -> bool:
		"""Return True if this state is the target."""

	def h(self, target: BaseState) -> float:
		"""Heuristic estimate from this state to target"""
		return 0.0

	@abstractmethod
	def get_iata(self) -> str:
		"""Return the IATA airport code represented by this state."""

	@abstractmethod
	def __eq__(self, value) -> bool:
		pass
	@abstractmethod
	def __hash__(self) -> int:
		pass
