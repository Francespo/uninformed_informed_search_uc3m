from open import Open
from closed import Closed
from state import State
from node import Node


class Solver:
	def __init__(self, open: Open, closed: Closed, target: State):
		self.open = open
		self.closed = closed
		self.target = target

	def dijkstra(self, src: State) -> Node | None:
		self.open.push(0.0, Node(src, g=0.0, parent=None))

		while not self.open.is_empty():
			node : Node = self.open.pop()

			if node.state in self.closed:
				continue

			self.closed.add(node.state)

			if node.state == self.target:
				return node

			for child_iata in node.state.children():
				child_state : State = State(child_iata)

				if not child_state in self.closed:
					new_g = node.g + State.haversine(node.state, child_state)
					self.open.push(new_g, Node(child_state, new_g, node))

		return None

	def astar(self, src: State) -> Node | None:
		self.open.push(0.0, Node(src, g=0.0, parent=None))

		while not self.open.is_empty():
			node : Node = self.open.pop()

			if node.state in self.closed:
				continue

			self.closed.add(node.state)

			if node.state == self.target:
				return node

			for child_iata in node.state.children():
				child_state : State = State(child_iata)

				if not child_state in self.closed:
					new_g = node.g + State.haversine(node.state, child_state)
					child_h = child_state.h(self.target)
					self.open.push(new_g + child_h, Node(child_state, new_g, node, child_h))

		return None	
