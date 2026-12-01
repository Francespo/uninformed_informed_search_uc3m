#!/usr/bin/env python3
from common import parse_cli, resolve_data_file, write_output
from closed import Closed
from load_data import populate_state_3
from open import Open
from solver import Solver
from state_3 import Flight, State_3


def parse_hhmm_seconds(hhmm: str) -> int:
	hh, mm = hhmm.split(":")
	return int(hh) * 3600 + int(mm) * 60


def format_hhmm(sec: int) -> str:
	return f"{sec // 3600:02d}:{(sec % 3600) // 60:02d}"


def main() -> None:
	lines, output_path = parse_cli()
	origin_iata, target_iata, start_str, layoff_str = lines[:4]

	populate_state_3(
		edges_path=resolve_data_file("edges.csv"),
		layoff_minutes=int(layoff_str),
	)

	src_state = State_3(origin_iata, parse_hhmm_seconds(start_str), is_start=True)
	solver = Solver(Open(), Closed(), src_state, State_3(target_iata, 0))
	if not solver.dijkstra():
		write_output(output_path, "No route found\n")
		return

	flights: list[Flight] = [
		s.flight for s in solver.solution
		if isinstance(s, State_3) and s.flight is not None
	]
	result = "\n".join(
		f"{fl.source} - {fl.destination} {fl.callsign} "
		f"{format_hhmm(fl.departure_sec)} - {format_hhmm(fl.landing_sec)}"
		for fl in flights
	) + "\n"
	write_output(output_path, result)


if __name__ == "__main__":
	main()
