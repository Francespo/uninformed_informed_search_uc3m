#!/usr/bin/env python3
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
	sys.path.insert(0, str(ROOT_DIR))

from closed import Closed
from load_data import populate_state
from open import Open
from solver import Solver
from state_12 import State_12


def resolve_data_file(filename: str) -> Path:
	"""Look for filename in current working directory, then in ./data/."""
	cwd_path = Path(filename)
	if cwd_path.exists():
		return cwd_path
	data_path = ROOT_DIR / "data" / filename
	return data_path


def main() -> None:
	if len(sys.argv) != 3:
		print(f"Usage: {sys.argv[0]} <input-file> <output-file>", file=sys.stderr)
		sys.exit(1)

	input_path = Path(sys.argv[1])
	output_path = Path(sys.argv[2])

	lines = [line.strip() for line in input_path.read_text(encoding="utf-8").splitlines() if line.strip()]
	origin_iata = lines[0]
	target_iata = lines[1]

	populate_state(
		vertices_path=resolve_data_file("vertices.csv"),
		edges_path=resolve_data_file("edges.csv"),
	)

	solver = Solver(Open(), Closed(), State_12(target_iata))
	goal_node = solver.dijkstra(State_12(origin_iata))

	if goal_node is None:
		result = "No route found\n"
	else:
		route = " - ".join(s.get_iata() for s in goal_node.reconstruct_path())
		result = f"{goal_node.g:.2f}\n{route}\n"

	print(result, end="")
	output_path.parent.mkdir(parents=True, exist_ok=True)
	output_path.write_text(result, encoding="utf-8")


if __name__ == "__main__":
	main()
