from __future__ import annotations
from bisect import bisect_left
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
		if landing_sec > departure_sec:
			self.duration_sec = landing_sec - departure_sec
		else:
			# Overnight flight across midnight (or full 24h if landing_sec == departure_sec)
			self.duration_sec = (SECONDS_PER_DAY - departure_sec) + landing_sec


class Departures:
	def __init__(self, flights: list[Flight]):
		self.flights: dict[tuple[str, str], list[Flight]] = {}
		self._departures: dict[tuple[str, str], list[int]] = {}

		grouped: dict[tuple[str, str], list[Flight]] = {}
		for flight in flights:
			grouped.setdefault((flight.source, flight.destination), []).append(flight)

		for key, flight_list in grouped.items():
			flight_list.sort(key=lambda f: (f.departure_sec, f.duration_sec))
			kept = self._prune_pareto_inferior(flight_list)
			self.flights[key] = kept
			self._departures[key] = [f.departure_sec for f in kept]

	@staticmethod
	def _prune_pareto_inferior(sorted_flights: list[Flight]) -> list[Flight]:
		"""Drop pareto-inferior flights overtaken by a later departure (including wrap-around)."""
		dedup: list[Flight] = []
		for f in sorted_flights:
			if not dedup or f.departure_sec != dedup[-1].departure_sec:
				dedup.append(f)

		min_arr = min(f.departure_sec + f.duration_sec for f in dedup) + SECONDS_PER_DAY
		kept: list[Flight] = []
		for f in reversed(dedup):
			arr = f.departure_sec + f.duration_sec
			if arr < min_arr:
				kept.append(f)
				min_arr = arr
		kept.reverse()
		return kept

	def arriving_soonest(self, source: str, destination: str, after_sec: int) -> tuple[Flight, int] | None:
		"""Return (best_flight, elapsed_seconds_from_after_sec) departing at or after after_sec and arriving soonest."""
		flights = self.flights.get((source, destination))
		if not flights:
			return None

		deps = self._departures[(source, destination)]
		idx = bisect_left(deps, after_sec)
		if idx < len(flights):
			best = flights[idx]
			wait_sec = best.departure_sec - after_sec
		else:
			# Missed today's last departure; take tomorrow's earliest-arriving flight
			best = flights[0]
			wait_sec = (SECONDS_PER_DAY - after_sec) + best.departure_sec

		return best, wait_sec + best.duration_sec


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
