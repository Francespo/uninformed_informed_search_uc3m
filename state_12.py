from __future__ import annotations
import math
from base_state import BaseState


class Airport_Data:
	def __init__(self, longitude, latitude, iata):
		self.longitude = longitude
		self.latitude = latitude
		self.iata = iata

	@staticmethod
	def haversine(a1: Airport_Data, a2: Airport_Data) -> float:
		latitude1 = math.radians(a1.latitude)
		longitude1 = math.radians(a1.longitude)
		latitude2 = math.radians(a2.latitude)
		longitude2 = math.radians(a2.longitude)
		dlon = longitude2 - longitude1
		dlat = latitude2 - latitude1
		a = math.sin(dlat / 2)**2 + math.cos(latitude1) * math.cos(latitude2) * math.sin(dlon / 2)**2
		c = 2 * math.asin(math.sqrt(a))
		radius_of_earth_km = 6371
		return c * radius_of_earth_km


class State_12(BaseState):
	AIRPORT_DATA: dict[str, Airport_Data] = None
	AIRPORT_NEIGHBORS: dict[str, list[str]] = None

	def __init__(self, c_IATA: str):
		self.c_iata = c_IATA

	def __eq__(self, value) -> bool:
		if not isinstance(value, State_12):
			return False
		return self.c_iata == value.c_iata

	def __hash__(self) -> int:
		return hash(self.c_iata)

	def get_iata(self) -> str:
		return self.c_iata

	def is_goal(self, target: BaseState) -> bool:
		return self == target

	def children(self) -> list[tuple[State_12, float]]:
		src_data = State_12.AIRPORT_DATA[self.c_iata]
		succ: list[tuple[State_12, float]] = []
		for child_iata in State_12.AIRPORT_NEIGHBORS.get(self.c_iata, []):
			dst_data = State_12.AIRPORT_DATA[child_iata]
			succ.append((State_12(child_iata), Airport_Data.haversine(src_data, dst_data)))
		return succ

	def h(self, target: BaseState) -> float:
		return Airport_Data.haversine(
			State_12.AIRPORT_DATA[self.c_iata],
			State_12.AIRPORT_DATA[target.get_iata()],
		)
