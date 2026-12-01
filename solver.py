from __future__ import annotations
from base_state import BaseState
from closed import Closed
from node import Node
from open import Open


class Solver:
	def __init__(self, open: Open, closed: Closed, start: BaseState, target: BaseState):
		self.open = open
		self.closed = closed
		self.start = start
		self.target = target
		self.solution: list[BaseState] = []
		self.cost: float = 0.0

	def astar(self, use_heuristic: bool = True) -> bool:
		"""Run A* (or Dijkstra when use_heuristic=False) from self.start to self.target."""
		self.solution = []
		self.cost = 0.0
		h0 = self.start.h(self.target) if use_heuristic else 0.0
		self.open.push(Node(self.start, g=0.0, parent=None, h=h0))

		while not self.open.is_empty():
			node = self.open.pop()
			if node in self.closed:
				continue
			self.closed.add(node)

			if node.state.is_goal(self.target):
				self.solution = self._reconstruct_path(node)
				self.cost = node.g
				return True

			for child_state, step_cost in node.state.children():
				new_g = node.g + step_cost
				child_h = child_state.h(self.target) if use_heuristic else 0.0
				child_node = Node(child_state, new_g, node, child_h)
				if child_node not in self.closed:
					self.open.push(child_node)

		return False

	def dijkstra(self) -> bool:
		"""Run Dijkstra (A* with h = 0)."""
		return self.astar(use_heuristic=False)

	@staticmethod
	def _reconstruct_path(goal_node: Node) -> list[BaseState]:
		states: list[BaseState] = []
		curr: Node | None = goal_node
		while curr is not None:
			states.append(curr.state)
			curr = curr.parent
		states.reverse()
		return states
