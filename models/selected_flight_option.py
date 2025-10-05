import random

from .city import City
from .domain import Domain
from .flight_option import FlightOption

from enums.flight_class import FlightClass

class SelectedFlightOption:
    flight_option: FlightOption
    selected_flight_class: FlightClass

    def __init__(self, domain: Domain, departure_destination: City, arrival_destination: City, user_flight_class: FlightClass):
        flight_options = [
            fo for fo in domain.flight_options
            if fo.flight.departure_airport.city == departure_destination and fo.flight.arrival_airport.city == arrival_destination
        ]

        if not flight_options:
            flight_options = [
                fo for fo in domain.flight_options
                if fo.flight.departure_airport.city == departure_destination
            ]

        if not flight_options:
            flight_options = domain.flight_options

        self.flight_option = random.choice(flight_options)
        self.selected_flight_class = user_flight_class
