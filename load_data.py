import csv
from pathlib import Path
from state import Airport_Data, State


def load_airport_data(vertices_path: str | Path = "data/vertices.csv", edges_path: str | Path = "data/edges.csv"
                      ) -> tuple[dict[str, Airport_Data], dict[str, list[str]]]:
    """Load airport coordinates and neighbor lists from CSV files."""
    airport_data: dict[str, Airport_Data] = {}
    neighbors_set: dict[str, set[str]] = {}

    with open(vertices_path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            iata = row["acronym"].strip()
            longitude = float(row["longitude_deg"])
            latitude = float(row["latitude_deg"])
            airport_data[iata] = Airport_Data(longitude, latitude, iata)
            neighbors_set[iata] = set()

    with open(edges_path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            origin = row["origin"].strip()
            destination = row["destination"].strip()
            if origin not in neighbors_set:
                neighbors_set[origin] = set()
            neighbors_set[origin].add(destination)

    airport_neighbors: dict[str, list[str]] = {
        iata: sorted(dests) for iata, dests in neighbors_set.items()
    }

    return airport_data, airport_neighbors


def populate_state(
    vertices_path: str | Path = "data/vertices.csv",
    edges_path: str | Path = "data/edges.csv",
) -> tuple[dict[str, Airport_Data], dict[str, list[str]]]:
    """Populate State.AIRPORT_DATA and State.AIRPORT_NEIGHBORS from CSV files."""
    airport_data, airport_neighbors = load_airport_data(vertices_path, edges_path)
    State.AIRPORT_DATA = airport_data
    State.AIRPORT_NEIGHBORS = airport_neighbors
    return airport_data, airport_neighbors


if __name__ == "__main__":
    data, neighbors = populate_state()
    print(f"Loaded {len(data)} airports and {sum(len(v) for v in neighbors.values())} directed edges.")
