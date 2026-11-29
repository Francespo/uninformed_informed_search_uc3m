from __future__ import annotations
from base_state import BaseState
from closed import Closed
from node import Node
from open import Open


class Solver:
	def __init__(self, open: Open, closed: Closed, target: BaseState):
		self.open = open
		self.closed = closed
		self.target = target

	def dijkstra(self, src: BaseState) -> Node | None:
		"""Run Dijkstra from src to self.target."""
		self.open.push(0.0, Node(src, g=0.0, parent=None))

		while not self.open.is_empty():
			node = self.open.pop()

			if node.state in self.closed:
				continue

			self.closed.add(node.state)

			if node.state.is_goal(self.target):
				return node

			for child_state, step_cost in node.state.children():
				if child_state not in self.closed:
					new_g = node.g + step_cost
					self.open.push(new_g, Node(child_state, new_g, node))

		return None

	def astar(self, src: BaseState) -> Node | None:
		"""Run A* from src to self.target using heuristic function h."""
		h0 = src.h(self.target)
		self.open.push(h0, Node(src, g=0.0, parent=None, h=h0))

		while not self.open.is_empty():
			node = self.open.pop()

			if node.state in self.closed:
				continue

			self.closed.add(node.state)

			if node.state.is_goal(self.target):
				return node

			for child_state, step_cost in node.state.children():
				if child_state not in self.closed:
					new_g = node.g + step_cost
					child_h = child_state.h(self.target)
					self.open.push(new_g + child_h, Node(child_state, new_g, node, child_h))

		return None
