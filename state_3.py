from __future__ import annotations
from base_state import BaseState

SECONDS_PER_DAY = 86400


class Flight:
	def __init__(
		self,
		source_iata: str,
		destination_iata: str,
		departure_sec: int,
		landing_sec: int,
		callsign: str = "",
	):
		self.source = source_iata
		self.destination = destination_iata
		self.departure_sec = departure_sec
		self.landing_sec = landing_sec
		self.callsign = callsign


class Departures:
	def __init__(self, flights: list[Flight]):
		self.flights: dict[tuple[str, str], list[Flight]] = {}
		for flight in flights:    #fill dictionary self.flights with flight from source to desitnation
			key = (flight.source, flight.destination)
			self.flights.setdefault(key, []).append(flight)
		for flight_list in self.flights.values():  #sorts each element in self.flights by landing time
			flight_list.sort(key=lambda f: f.landing_sec)

	def arriving_soonest(self, source: str, destination: str, after_sec: int) -> tuple[Flight, int] | None:
		"""Return (best_flight, elapsed_seconds_from_after_sec) arriving soonest, but departing after after_sec."""
		flights = self.flights.get((source, destination), [])
		if not flights:
			return None

		best_flight: Flight | None = None
		best_elapsed: int | None = None

		for flight in flights:
			if flight.departure_sec >= after_sec:
				wait_sec = flight.departure_sec - after_sec
			else:
				# Missed today's departure; wait past midnight until tomorrow's flight
				wait_sec = (SECONDS_PER_DAY - after_sec) + flight.departure_sec

			if flight.landing_sec > flight.departure_sec:
				duration_sec = flight.landing_sec - flight.departure_sec
			else:
				# Overnight flight across midnight (or full 24h if landing_sec == departure_sec)
				duration_sec = (SECONDS_PER_DAY - flight.departure_sec) + flight.landing_sec

			elapsed = wait_sec + duration_sec
			if best_elapsed is None or elapsed < best_elapsed:
				best_elapsed = elapsed
				best_flight = flight

		return (best_flight, best_elapsed) if best_flight is not None and best_elapsed is not None else None


class State_3(BaseState):
	DEPARTURES: Departures = None
	AIRPORT_NEIGHBORS: dict[str, list[str]] = None
	LAYOFF_TIME: int = 0  # minimum layover in minutes

	def __init__(
		self,
		c_IATA: str,
		last_landing_sec: int,
		is_start: bool = False,
		flight: Flight | None = None,
	):
		self.current_airport_iata = c_IATA
		self.last_landing_sec = last_landing_sec
		self.is_start = is_start
		self.flight = flight

	def __eq__(self, value) -> bool:
		if not isinstance(value, State_3):
			return False
		return (
			self.current_airport_iata == value.current_airport_iata
			and self.last_landing_sec == value.last_landing_sec
		)

	def __hash__(self) -> int:
		return hash((self.current_airport_iata, self.last_landing_sec))

	def get_iata(self) -> str:
		return self.current_airport_iata

	def is_goal(self, target: BaseState) -> bool:
		return isinstance(target, State_3) and self.current_airport_iata == target.current_airport_iata

	def children(self) -> list[tuple[State_3, float]]:
		layover_sec = 0 if self.is_start else State_3.LAYOFF_TIME * 60
		earliest_dep = (self.last_landing_sec + layover_sec) % SECONDS_PER_DAY
		succ: list[tuple[State_3, float]] = []

		for destination_iata in State_3.AIRPORT_NEIGHBORS.get(self.current_airport_iata, []):
			res = State_3.DEPARTURES.arriving_soonest(self.current_airport_iata, destination_iata, earliest_dep)
			if res is not None:
				best_flight, elapsed_from_dep = res
				child = State_3(
					destination_iata,
					best_flight.landing_sec,
					is_start=False,
					flight=best_flight,
				)
				succ.append((child, float(layover_sec + elapsed_from_dep)))

		return succ
