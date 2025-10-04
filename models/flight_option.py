from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Dict

from .flight import Flight

from enums.flight_class import FlightClass

@dataclass
class FlightOption:
	flight: Flight
	departure: datetime
	arrival: datetime
	price_by_class: Dict[FlightClass, float]

	def price(self, flight_class: FlightClass) -> float:
		return self.price_by_class.get(flight_class, float("inf"))

	def duration(self) -> timedelta:
		return self.arrival - self.departure
