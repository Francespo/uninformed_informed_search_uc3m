import csv
from pathlib import Path
from state_12 import Airport_Data, State_12
from state_3 import Departures, Flight, State_3


def load_airport_data(
    vertices_path: str | Path = "data/vertices.csv",
    edges_path: str | Path = "data/edges.csv",
) -> tuple[dict[str, Airport_Data], dict[str, list[tuple[str, float]]]]:
    """Load airport coordinates and neighbor (destination, haversine_km) lists from CSV files."""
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
            neighbors_set.setdefault(origin, set()).add(destination)

    airport_neighbors: dict[str, list[tuple[str, float]]] = {
        iata: [
            (dest, Airport_Data.haversine(airport_data[iata], airport_data[dest]))
            for dest in sorted(dests)
        ]
        for iata, dests in neighbors_set.items()
    }

    return airport_data, airport_neighbors


def populate_state(
    vertices_path: str | Path = "data/vertices.csv",
    edges_path: str | Path = "data/edges.csv",
) -> tuple[dict[str, Airport_Data], dict[str, list[tuple[str, float]]]]:
    """Populate State_12.AIRPORT_DATA and State_12.AIRPORT_NEIGHBORS from CSV files."""
    airport_data, airport_neighbors = load_airport_data(vertices_path, edges_path)
    State_12.AIRPORT_DATA = airport_data
    State_12.AIRPORT_NEIGHBORS = airport_neighbors
    return airport_data, airport_neighbors


def _parse_iso_seconds(iso_str: str) -> int:
    time_part = iso_str.strip().split("T")[1].rstrip("Z")
    hh, mm, ss = time_part.split(":")
    return int(hh) * 3600 + int(mm) * 60 + int(ss)


def load_flights_data(
    edges_path: str | Path = "data/edges.csv",
) -> tuple[list[Flight], dict[str, list[str]]]:
    """Load Flight objects and adjacency list from edges.csv."""
    flights: list[Flight] = []
    neighbors_set: dict[str, set[str]] = {}

    with open(edges_path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            origin = row["origin"].strip()
            destination = row["destination"].strip()
            callsign = (
                row["callsign"].strip()
                or row["flight_number"].strip()
                or row["flight_edge_id"].strip()
            )
            dep_sec = _parse_iso_seconds(row["departure_time_utc"])
            arr_sec = _parse_iso_seconds(row["arrival_time_utc"])

            flights.append(Flight(origin, destination, dep_sec, arr_sec, callsign))
            neighbors_set.setdefault(origin, set()).add(destination)

    airport_neighbors: dict[str, list[str]] = {
        iata: sorted(dests) for iata, dests in neighbors_set.items()
    }
    return flights, airport_neighbors


def populate_state_3(
    edges_path: str | Path = "data/edges.csv",
    layoff_minutes: int = 0,
) -> tuple[Departures, dict[str, list[str]]]:
    """Populate State_3.DEPARTURES, State_3.AIRPORT_NEIGHBORS, and State_3.LAYOFF_TIME."""
    flights, airport_neighbors = load_flights_data(edges_path)
    departures = Departures(flights)
    State_3.DEPARTURES = departures
    State_3.AIRPORT_NEIGHBORS = airport_neighbors
    State_3.LAYOFF_TIME = layoff_minutes
    return departures, airport_neighbors
