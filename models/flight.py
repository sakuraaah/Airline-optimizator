from dataclasses import dataclass

from .airline import Airline
from .airport import Airport

@dataclass
class Flight:
	flight_number: str
	airline: Airline
	departure_airport: Airport
	arrival_airport: Airport
