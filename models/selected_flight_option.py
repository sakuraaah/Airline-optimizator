from dataclasses import dataclass

from .flight_option import FlightOption

from enums.flight_class import FlightClass

@dataclass
class SelectedFlightOption:
	flight_option: FlightOption
	selected_flight_class: FlightClass
