from .penalties import (
    ADDITIONAL_DESTINATION_TIME_PENALTY,
    ADDITIONAL_TRANSFER_TIME_PENALTY,
    FLIGHT_CLASS_MISMATCH_PENALTY_COEFFICIENT,
    FLIGHT_OPTION_INCONSISTENCY_PENALTY,
    INCORRECT_FINISH_DESTINATION_PENALTY,
    INCORRECT_START_DESTINATION_PENALTY,
    INSUFFICIENT_DESTINATION_TIME_PENALTY,
    INSUFFICIENT_TRANSFER_TIME_PENALTY,
    MISSING_DESTINATION_PENALTY,
)

from models.city import City
from models.flight_option import FlightOption
from models.selected_flight_option import SelectedFlightOption

from enums.flight_class import FlightClass
from enums.city_name import CityName

FLIGHT_CLASS_VALUE = {
    FlightClass.ECONOMY: 0,
    FlightClass.PREMIUM_ECONOMY: 1,
    FlightClass.BUSINESS: 2,
    FlightClass.FIRST_CLASS: 3,
}

DESTINATION_TIME = 72 # 3 days

TRANSFER_TIME = 1 # 1 hour

def calculate_cost(route: list[SelectedFlightOption], user_destinations: list[City], user_flight_class: FlightClass) -> float:
    start_destination, *desired_destinations = user_destinations

    total_price = 0
    total_flight_class_mismatch_penalty = 0

    total_destination_time_penalty = 0
    total_transfer_time_penalty = 0

    total_missing_destination_penalty = 0

    incorrect_start_penalty = 0
    incorrect_intermediate_penalty = 0
    incorrect_finish_penalty = 0

    actual_destinations: list[CityName] = []

    prev_flight_option: FlightOption | None  = None

    for selected_flight_option in route:
        flight_option, selected_flight_class = selected_flight_option.flight_option, selected_flight_option.selected_flight_class

        total_price += flight_option.price(selected_flight_class)
        total_flight_class_mismatch_penalty += max(0, FLIGHT_CLASS_VALUE[user_flight_class] - FLIGHT_CLASS_VALUE[selected_flight_class]) * FLIGHT_CLASS_MISMATCH_PENALTY_COEFFICIENT

        current_destination: City = flight_option.flight.departure_airport.city

        if prev_flight_option is None:
            if current_destination != start_destination:
                incorrect_start_penalty = INCORRECT_START_DESTINATION_PENALTY
        else:
            if prev_flight_option.flight.arrival_airport != flight_option.flight.departure_airport:
                incorrect_intermediate_penalty += FLIGHT_OPTION_INCONSISTENCY_PENALTY

            actual_destinations.append(current_destination.name)
            time_spent = (flight_option.departure - prev_flight_option.arrival).total_seconds() / 3600

            if current_destination in desired_destinations:
                if time_spent < DESTINATION_TIME:
                    total_destination_time_penalty += (DESTINATION_TIME - time_spent) * INSUFFICIENT_DESTINATION_TIME_PENALTY
                elif time_spent > DESTINATION_TIME:
                    total_destination_time_penalty += (time_spent - DESTINATION_TIME) * ADDITIONAL_DESTINATION_TIME_PENALTY
            else:
                if time_spent < TRANSFER_TIME:
                    total_transfer_time_penalty += (TRANSFER_TIME - time_spent) * INSUFFICIENT_TRANSFER_TIME_PENALTY
                elif time_spent > TRANSFER_TIME:
                    total_transfer_time_penalty += (time_spent - TRANSFER_TIME) * ADDITIONAL_TRANSFER_TIME_PENALTY

        prev_flight_option = flight_option

    if (prev_flight_option.flight.arrival_airport.city != start_destination):
        incorrect_finish_penalty = INCORRECT_FINISH_DESTINATION_PENALTY

    for destination in desired_destinations:
        if destination.name not in actual_destinations:
            total_missing_destination_penalty += MISSING_DESTINATION_PENALTY

    return total_price + total_flight_class_mismatch_penalty + total_destination_time_penalty + total_transfer_time_penalty + total_missing_destination_penalty + incorrect_start_penalty + incorrect_intermediate_penalty + incorrect_finish_penalty
