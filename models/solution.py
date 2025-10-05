from dataclasses import dataclass

from .city import City
from .selected_flight_option import SelectedFlightOption

from enums.flight_class import FlightClass

from optimizer.cost import calculate_cost

@dataclass
class Solution:
    route: list[SelectedFlightOption]
    cost: float | None = None

    def calculate_cost(self, user_destinations: list[City], user_flight_class: FlightClass) -> float:
        if self.cost is None:
            self.cost = calculate_cost(self.route, user_destinations, user_flight_class)

        return self.cost
    
    def get_destinations(self) -> list[City]:
        arrival_destinations = [s.flight_option.flight.arrival_airport.city for s in self.route]
        start_destination = self.route[0].flight_option.flight.departure_airport.city

        return [start_destination, *arrival_destinations]
