from dataclasses import dataclass

from enums.airline_name import AirlineName
from enums.flight_class import FlightClass

@dataclass
class Airline:
	name: AirlineName
	available_classes: list[FlightClass]
