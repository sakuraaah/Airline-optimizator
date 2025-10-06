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

    def __str__(self):
        lines = ["=== Solution ==="]
        for i, sfo in enumerate(self.route, start=1):
            flight = sfo.flight_option.flight
            airline = flight.airline.name.value
            dep_airport = flight.departure_airport.name.value
            dep_city = flight.departure_airport.city.name.value
            arr_airport = flight.arrival_airport.name.value
            arr_city = flight.arrival_airport.city.name.value
            flight_number = flight.flight_number
            flight_class = sfo.selected_flight_class.value
            dep_time = sfo.flight_option.departure.strftime("%Y-%m-%d %H:%M")
            arr_time = sfo.flight_option.arrival.strftime("%Y-%m-%d %H:%M")
            price = sfo.flight_option.price(sfo.selected_flight_class)

            lines.append(f"{i}. {airline} {flight_number}")
            lines.append(f"   From: {dep_city} ({dep_airport})  →  To: {arr_city} ({arr_airport})")
            lines.append(f"   Class: {flight_class}")
            lines.append(f"   Departure: {dep_time}")
            lines.append(f"   Arrival:   {arr_time}")
            lines.append(f"   Price: {price:.2f}€\n")

        lines.append(f"Total cost: {self.cost}\n")

        return "\n".join(lines)

    def __repr__(self):
        lines = ["=== Solution ==="]
        for sfo in self.route:
            flight = sfo.flight_option.flight
            dep_airport = flight.departure_airport.name.value
            arr_airport = flight.arrival_airport.name.value
            flight_class = sfo.selected_flight_class.value[0]
            dep_time = sfo.flight_option.departure.strftime("%d-%m %H:%M")
            arr_time = sfo.flight_option.arrival.strftime("%d-%m %H:%M")
            price = sfo.flight_option.price(sfo.selected_flight_class)

            lines.append(f"{dep_airport}->{arr_airport} | {flight_class} | {dep_time}-{arr_time} | {price:.0f}€")

        lines.append(f"Total cost: {self.cost}\n")

        return "\n".join(lines)
