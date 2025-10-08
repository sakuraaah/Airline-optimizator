from typing import Tuple

from .penalties import (
    ADDITIONAL_DESTINATION_TIME_PENALTY,
    ADDITIONAL_TRANSFER_TIME_PENALTY,
    FLIGHT_CLASS_MISMATCH_PENALTY_COEFFICIENT,
    HARD_FLIGHT_OPTION_INCONSISTENCY_PENALTY,
    HARD_INCORRECT_FINISH_DESTINATION_PENALTY,
    HARD_INCORRECT_START_DESTINATION_PENALTY,
    HARD_INSUFFICIENT_TRANSFER_TIME_PENALTY,
    HARD_MISSING_DESTINATION_PENALTY,
    INSUFFICIENT_DESTINATION_TIME_PENALTY,
)

from enums.flight_class import FlightClass
from enums.city_name import CityName

from models.city import City
from models.selected_flight_option import SelectedFlightOption

from utils.constants import FLIGHT_CLASS_VALUE
from utils.helpers import sliding_tuples

DESTINATION_TIME = 72 # 3 days

TRANSFER_TIME = 1 # 1 hour

def calculate_cost(route: list[SelectedFlightOption], user_destinations: list[City], user_flight_class: FlightClass) -> Tuple[float, float]:
    start_destination, *desired_destinations = user_destinations

    total_price = sum(sfo.flight_option.price(sfo.selected_flight_class) for sfo in route)
    total_flight_class_mismatch_penalty = sum(calculate_flight_class_mismatch_penalty(user_flight_class, sfo.selected_flight_class) for sfo in route)

    actual_destinations = [sfo.flight_option.flight.arrival_airport.city.name for sfo in route]
    total_missing_destination_penalty = calculate_missing_destination_penalty(desired_destinations, actual_destinations)

    first_sfo, last_sfo = (route[0], route[-1])
    connected_flights_list = sliding_tuples(route, 2)

    incorrect_start_penalty = calculate_incorrrect_start_penalty(first_sfo, start_destination)
    incorrect_finish_penalty = calculate_incorrrect_finish_penalty(last_sfo, start_destination)
    incorrect_intermediate_penalty = 0

    total_insufficient_transfer_time_penalty = 0

    total_destination_time_penalty = 0
    total_transfer_time_penalty = 0

    for prev_sfo, next_sfo in connected_flights_list:
        incorrect_intermediate_penalty += calculate_incorrrect_intermediate_penalty(prev_sfo, next_sfo)

        if (prev_sfo.is_flight_to_transfer):
            hard, soft = calculate_transfer_time_penalty(prev_sfo, next_sfo)

            total_insufficient_transfer_time_penalty += hard
            total_transfer_time_penalty += soft
        else:
            hard, soft = calculate_destination_time_penalty(prev_sfo, next_sfo)

            total_insufficient_transfer_time_penalty += hard
            total_destination_time_penalty += soft

    hard_penalties = total_missing_destination_penalty + incorrect_start_penalty + incorrect_intermediate_penalty + incorrect_finish_penalty + total_insufficient_transfer_time_penalty
    soft_penalties = total_price + total_flight_class_mismatch_penalty + total_destination_time_penalty + total_transfer_time_penalty

    return hard_penalties, soft_penalties

def calculate_flight_class_mismatch_penalty(desired_flight_class: FlightClass, actual_flight_class: FlightClass) -> float:
    soft = 0
    
    desired_flight_class_value = FLIGHT_CLASS_VALUE[desired_flight_class]
    actual_flight_class_value = FLIGHT_CLASS_VALUE[actual_flight_class]

    if desired_flight_class_value > actual_flight_class_value:
        soft = (desired_flight_class_value - actual_flight_class_value) * FLIGHT_CLASS_MISMATCH_PENALTY_COEFFICIENT

    return soft

def calculate_missing_destination_penalty(desired_destinations: list[City], actual_destinations: list[CityName]) -> float:
    hard = 0

    for destination in desired_destinations:
        if destination.name not in actual_destinations:
            hard += HARD_MISSING_DESTINATION_PENALTY

    return hard

def calculate_incorrrect_start_penalty(sfo: SelectedFlightOption, start_destination: City) -> float:
    hard = 0

    if sfo.flight_option.flight.departure_airport.city != start_destination:
        hard = HARD_INCORRECT_START_DESTINATION_PENALTY

    return hard

def calculate_incorrrect_finish_penalty(sfo: SelectedFlightOption, start_destination: City) -> float:
    hard = 0

    if (sfo.flight_option.flight.arrival_airport.city != start_destination):
        hard = HARD_INCORRECT_FINISH_DESTINATION_PENALTY

    return hard

def calculate_incorrrect_intermediate_penalty(prev_sfo: SelectedFlightOption, next_sfo: SelectedFlightOption) -> float:
    hard = 0

    if prev_sfo.flight_option.flight.arrival_airport != next_sfo.flight_option.flight.departure_airport:
        hard = HARD_FLIGHT_OPTION_INCONSISTENCY_PENALTY

    return hard

def calculate_transfer_time_penalty(prev_sfo: SelectedFlightOption, next_sfo: SelectedFlightOption) -> Tuple[float, float]:
    hard = soft = 0

    time_spent = (next_sfo.flight_option.departure - prev_sfo.flight_option.arrival).total_seconds() / 3600

    if prev_sfo.flight_option.flight.arrival_airport != next_sfo.flight_option.flight.departure_airport:
        if time_spent > TRANSFER_TIME:
            soft = (time_spent - TRANSFER_TIME) * ADDITIONAL_TRANSFER_TIME_PENALTY
        elif time_spent < TRANSFER_TIME:
            hard = (TRANSFER_TIME - time_spent) * HARD_INSUFFICIENT_TRANSFER_TIME_PENALTY

    return hard, soft

def calculate_destination_time_penalty(prev_sfo: SelectedFlightOption, next_sfo: SelectedFlightOption) -> Tuple[float, float]:
    hard = soft = 0

    time_spent = (next_sfo.flight_option.departure - prev_sfo.flight_option.arrival).total_seconds() / 3600

    if prev_sfo.flight_option.flight.arrival_airport != next_sfo.flight_option.flight.departure_airport:
        if time_spent > DESTINATION_TIME:
            soft = (time_spent - DESTINATION_TIME) * ADDITIONAL_DESTINATION_TIME_PENALTY
        elif time_spent < DESTINATION_TIME:
            soft = (DESTINATION_TIME - time_spent) * INSUFFICIENT_DESTINATION_TIME_PENALTY

            if (time_spent < TRANSFER_TIME):
                hard = (TRANSFER_TIME - time_spent) * HARD_INSUFFICIENT_TRANSFER_TIME_PENALTY

    return hard, soft
