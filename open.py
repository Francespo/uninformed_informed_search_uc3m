import heapq
from state import State

class Open:

	def __init__(self):
		self.heap : list[tuple[int, State]] = []
		
	def push(self, distance : int, state : State):
		heapq.heappush(self.heap, (distance, state))
	
	def pop(self):
		return heapq.heappop(self.heap)

	def peak(self):
		return self.heap[0] if self.heap else None
        
    