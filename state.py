from __future__ import annotations
import math


class Airport_Data:
	def __init__(self, longitude, latitude, iata):
		self.longitude = longitude
		self.latitude = latitude
		self.iata = iata

class State:
	AIRPORT_DATA : dict[str, Airport_Data] = None
	AIRPORT_NEIGHBORS : dict[str, list[str]] = None

	@staticmethod
	def get_latitude(state : State):
		return State.AIRPORT_DATA[state.c_iata].latitude
	@staticmethod
	def get_longitude(state : State):
		return State.AIRPORT_DATA[state.c_iata].longitude
	@staticmethod
	def haversine(state1 : State, state2 : State) -> float:
		latitude1 = math.radians(State.get_latitude(state1))
		longitude1 = math.radians(State.get_longitude(state1))
		latitude2 = math.radians(State.get_latitude(state2))
		longitude2 = math.radians(State.get_longitude(state2))
		dlon = longitude2 - longitude1
		dlat = latitude2 - latitude1
		a = math.sin(dlat / 2)**2 + math.cos(latitude1) * math.cos(latitude2) * math.sin(dlon / 2)**2
		c = 2 * math.asin(math.sqrt(a))
		
		radius_of_earth_km = 6371
		
		return c * radius_of_earth_km
	
	def __init__(self, c_IATA : str):
		self.c_iata = c_IATA
	def __eq__(self, value):
		if not isinstance(value, State):
			return False
		return self.c_iata == value.c_iata
	def __hash__(self) -> int:
		return hash(self.c_iata)


	def children(self) -> list[str]:
		return State.AIRPORT_NEIGHBORS[self.c_iata]
	
	def h(self, other : State) -> float:
		diflat : float = State.get_latitude(self) - State.get_latitude(other)
		diflong : float = State.get_longitude(self) - State.get_longitude(other)
		distance : float = math.sqrt((diflat)**2 + (diflong)**2)
		
		return distance
