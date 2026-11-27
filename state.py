from __future__ import annotations
import math
import heqpq


class Airport_Data:
	def __init__(self, longitude, latitude, iata):
		self.longitude = longitude
		self.latitude = latitude
		self.iata = iata

class State:
	T_STATE : State = None
	AIRPORT_DATA : dict[str, Airport_Data] = None
	AIRPORT_NEIGHBORS : dict[str, list[str]] = None

	@staticmethod
	def get_latitude(state : State):
		return State.AIRPORT_DATA[state.c_iata].latitude
	@staticmethod
	def get_longitude(state : State):
		return State.AIRPORT_DATA[state.c_iata].longitude

	
	def __init__(self, c_IATA : str, c_distance: float):
		self.c_iata = c_IATA
		self.c_distance = c_distance
	def __eq__(self, value):
		if not isinstance(value, State):
			return False
		return self.c_iata == value.c_iata


	def children(self) -> list[str]:
		return State.AIRPORT_NEIGHBORS[self.c_iata]
	
	def h(self, other : State) -> int:
		diflat : float = State.get_latitude(self) - State.get_latitude(other)
		diflong : float = State.get_longitude(self) - State.get_longitude(other)
		distance : float = math.sqrt((diflat)**2 + (diflong)**2)
		
		return int(round(distance))
	
	def haversine(self, other : State) -> int:
		latitude1 = math.radians(State.get_latitude(self))
		longitude1 = math.radians(State.get_longitude(self))
		latitude2 = math.radians(State.get_latitude(other))
		longitude2 = math.radians(State.get_longitude(other))
		dlon = longitude2 - longitude1
		dlat = latitude2 - latitude1
		a = math.sin(dlat / 2)**2 + math.cos(latitude1) * math.cos(latitude2) * math.sin(dlon / 2)**2
		c = 2 * math.asin(math.sqrt(a))
		
		radius_of_earth_km = 6371
		
		return int(round(c * radius_of_earth_km))

class Brute_Force_Solver:
	def __init__(self, open : Open, closed : Closed, target : State):
		self.open = open
		self.closed = closed
		self.target = target

	def dijkstra(self, src):
		self.open.add(0, src)		
		while self.open:
			d, node = self.open.pop()
			if node in self.closed:
				continue
			self.closed.add(node)
		    # Traverse adjacent vertices
			for child in node.children():
		        weight = State.haversine(node, child)
			# Update distance if a shorter path is found
				if math.dist[child] > d + weight:
					dist[child] = d + weight
					heapq.heappush(pq, (dist[child], child))
		return dist


	

	
	