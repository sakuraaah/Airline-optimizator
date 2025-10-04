from .airline import Airline
from .airport import Airport
from .city import City
from .flight_option import FlightOption
from .flight import Flight

from utils.constants import TOTAL_FLIGHT_OPTIONS
from utils.generator import generate_instances

class Domain:
    airlines: list[Airline]
    airports: list[Airport]
    cities: list[City]
    flight_options: list[FlightOption]
    flights: list[Flight]

    def __init__(self):
        airlines, airports, cities, flight_options, flights = generate_instances(TOTAL_FLIGHT_OPTIONS)

        self.airlines = airlines
        self.airports = airports
        self.cities = cities
        self.flights = flights
        self.flight_options = flight_options
