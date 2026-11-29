#!/usr/bin/env python3
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
	sys.path.insert(0, str(ROOT_DIR))

from closed import Closed
from load_data import populate_state_3
from open import Open
from solver import Solver
from state_3 import Flight, State_3


def resolve_data_file(filename: str) -> Path:
	"""Look for filename in current working directory, then in ./data/."""
	cwd_path = Path(filename)
	if cwd_path.exists():
		return cwd_path
	return ROOT_DIR / "data" / filename


def parse_hhmm_seconds(hhmm: str) -> int:
	hh, mm = hhmm.strip().split(":")
	return int(hh) * 3600 + int(mm) * 60


def format_hhmm(sec: int) -> str:
	return f"{sec // 3600:02d}:{(sec % 3600) // 60:02d}"


def main() -> None:
	if len(sys.argv) != 3:
		print(f"Usage: {sys.argv[0]} <input-file> <output-file>", file=sys.stderr)
		sys.exit(1)

	input_path = Path(sys.argv[1])
	output_path = Path(sys.argv[2])

	lines = [line.strip() for line in input_path.read_text(encoding="utf-8").splitlines() if line.strip()]
	origin_iata = lines[0]
	target_iata = lines[1]
	start_sec = parse_hhmm_seconds(lines[2])
	layoff_minutes = int(lines[3])

	populate_state_3(
		edges_path=resolve_data_file("edges.csv"),
		layoff_minutes=layoff_minutes,
	)

	src_state = State_3(origin_iata, start_sec, is_start=True)
	target_state = State_3(target_iata, 0)
	solver = Solver(Open(), Closed(), target_state)
	goal_node = solver.dijkstra(src_state)

	if goal_node is None:
		result = "No route found\n"
	else:
		flights: list[Flight] = [
			s.flight for s in goal_node.reconstruct_path()
			if isinstance(s, State_3) and s.flight is not None
		]
		result = "\n".join(
			f"{fl.source} - {fl.destination} {fl.callsign} "
			f"{format_hhmm(fl.departure_sec)} - {format_hhmm(fl.landing_sec)}"
			for fl in flights
		) + "\n"

	print(result, end="")
	output_path.parent.mkdir(parents=True, exist_ok=True)
	output_path.write_text(result, encoding="utf-8")


if __name__ == "__main__":
	main()
