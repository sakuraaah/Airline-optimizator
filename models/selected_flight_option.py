import random

from .city import City
from .domain import Domain
from .flight_option import FlightOption

from enums.flight_class import FlightClass

class SelectedFlightOption:
    flight_option: FlightOption
    selected_flight_class: FlightClass
    is_flight_to_transfer: bool

    def __init__(self, domain: Domain, departure_destination: City, arrival_destination: City, user_destinations: list[City], user_flight_class: FlightClass):
        selected_flight_class = user_flight_class
        is_flight_to_transfer = arrival_destination in user_destinations

        flight_options = [
            fo for fo in domain.flight_options
            if fo.flight.departure_airport.city == departure_destination and fo.flight.arrival_airport.city == arrival_destination
        ]

        if not flight_options:
            is_flight_to_transfer = True

            flight_options = [
                fo for fo in domain.flight_options
                if fo.flight.departure_airport.city == departure_destination
            ]

        if not flight_options:
            flight_options = domain.flight_options

        flight_option = random.choice(flight_options)

        if (flight_option.price(selected_flight_class) == -1):
            selected_flight_class = random.choice(flight_option.flight.airline.available_classes)

        self.flight_option = flight_option
        self.selected_flight_class = selected_flight_class
        self.is_flight_to_transfer = is_flight_to_transfer
