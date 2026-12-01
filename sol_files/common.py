from __future__ import annotations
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
	return ROOT_DIR / "data" / filename


def parse_cli() -> tuple[list[str], Path]:
	"""Validate CLI arguments and return non-empty input lines and output path."""
	if len(sys.argv) != 3:
		print(f"Usage: {sys.argv[0]} <input-file> <output-file>", file=sys.stderr)
		sys.exit(1)

	input_path = Path(sys.argv[1])
	output_path = Path(sys.argv[2])
	lines = [
		line.strip()
		for line in input_path.read_text(encoding="utf-8").splitlines()
		if line.strip()
	]
	return lines, output_path


def write_output(output_path: Path, result: str) -> None:
	"""Print result to stdout and write it to output_path."""
	print(result, end="")
	output_path.parent.mkdir(parents=True, exist_ok=True)
	output_path.write_text(result, encoding="utf-8")


def run_distance_solver(use_heuristic: bool) -> None:
	"""Run Part 1 (Dijkstra) or Part 2 (A*) from CLI input and write output."""
	lines, output_path = parse_cli()
	origin_iata, target_iata = lines[0], lines[1]

	populate_state(
		vertices_path=resolve_data_file("vertices.csv"),
		edges_path=resolve_data_file("edges.csv"),
	)

	solver = Solver(Open(), Closed(), State_12(origin_iata), State_12(target_iata))
	if not solver.astar(use_heuristic=use_heuristic):
		write_output(output_path, "No route found\n")
		return

	route = " - ".join(s.get_iata() for s in solver.solution)
	write_output(output_path, f"{solver.cost:.2f}\n{route}\n")
