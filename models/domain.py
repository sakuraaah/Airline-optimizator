import pickle
from pathlib import Path

from .airline import Airline
from .airport import Airport
from .city import City
from .flight_option import FlightOption
from .flight import Flight

from utils.generator import generate_instances

SAVE_DIR = "storage"

class Domain:
    airlines: list[Airline]
    airports: list[Airport]
    cities: list[City]
    flight_options: list[FlightOption]
    flights: list[Flight]
    total_flight_options: int

    def __init__(self, total_flight_options: int, generate_data = True):
        if generate_data:
            airlines, airports, cities, flight_options, flights = generate_instances(total_flight_options)
        else:
            airlines, airports, cities, flight_options, flights = self.load_from_json(total_flight_options)

        self.airlines = airlines
        self.airports = airports
        self.cities = cities
        self.flights = flights
        self.flight_options = flight_options
        self.total_flight_options = total_flight_options

    def store_to_json(self):
        save_dir = Path(SAVE_DIR)
        save_dir.mkdir(parents=True, exist_ok=True)
        file_path = save_dir / f"domain_{self.total_flight_options}.pkl"

        with open(file_path, "wb") as f:
            pickle.dump((self.airlines, self.airports, self.cities, self.flight_options, self.flights), f)

        print(f"Saved domain file to {file_path}")

    def load_from_json(self, total_flight_options: int):
        save_dir = Path(SAVE_DIR)
        file_path = save_dir / f"domain_{total_flight_options}.pkl"

        with open(file_path, "rb") as f:
            airlines, airports, cities, flight_options, flights = pickle.load(f)

        return airlines, airports, cities, flight_options, flights
