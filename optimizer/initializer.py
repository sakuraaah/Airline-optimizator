import copy
import random

from enums.flight_class import FlightClass
from enums.reschedule_type import RescheduleType
from enums.step_type import StepType

from models.city import City
from models.domain import Domain
from models.flight_option import FlightOption
from models.selected_flight_option import SelectedFlightOption
from models.solution import Solution

from utils.constants import STEP_TYPE_WEIGHTS
from utils.helpers import sliding_tuples

def create_solution(domain: Domain, user_destinations: list[City], user_flight_class: FlightClass) -> Solution:
    route = []

    start_destination, *desired_destinations = user_destinations

    complete_destinations = [start_destination, *desired_destinations, start_destination]
    connected_destinations = sliding_tuples(complete_destinations, 2)

    for departure_destination, arrival_destination in connected_destinations:
        selected_flight_option = SelectedFlightOption(domain, departure_destination, arrival_destination, user_destinations, user_flight_class)
        route.append(selected_flight_option)

    return Solution(route, user_destinations, user_flight_class)

def create_new_solution(solution: Solution, domain: Domain, user_destinations: list[City], user_flight_class: FlightClass) -> Solution:
    selected_step_type = random.choices(list(STEP_TYPE_WEIGHTS.keys()), weights=STEP_TYPE_WEIGHTS.values())[0]

    match selected_step_type:
        case StepType.SWAP_DESTINATIONS:
            return swap_destinations(solution, domain, user_destinations, user_flight_class)

        case StepType.ADD_DESTINATION:
            return add_destination(solution, domain, user_destinations, user_flight_class)

        case StepType.REMOVE_DESTINATION:
            return remove_destination(solution, domain, user_destinations, user_flight_class)

        case StepType.SWITCH_FLIGHT_CLASS:
            return switch_flight_class(solution, domain, user_destinations, user_flight_class)

        case StepType.SWITCH_AIRLINE:
            return switch_airline(solution, domain, user_destinations, user_flight_class)

        case StepType.SWITCH_DEPARTURE:
            return switch_departure(solution, domain, user_destinations, user_flight_class)

def swap_destinations(solution: Solution, domain: Domain, user_destinations: list[City], user_flight_class: FlightClass) -> Solution:
    new_solution = copy.deepcopy(solution)

    route_groups = sliding_tuples(new_solution.route, 4)

    if not route_groups:
        return new_solution

    a, b, c, d = random.choice(route_groups)

    new_a = SelectedFlightOption(domain, a.flight_option.flight.departure_airport.city, c.flight_option.flight.departure_airport.city, user_destinations, user_flight_class)
    new_b = SelectedFlightOption(domain, c.flight_option.flight.departure_airport.city, b.flight_option.flight.departure_airport.city, user_destinations, user_flight_class)
    new_c = SelectedFlightOption(domain, b.flight_option.flight.departure_airport.city, d.flight_option.flight.departure_airport.city, user_destinations, user_flight_class)
    
    i = new_solution.route.index(a)

    new_solution.route[i] = new_a
    new_solution.route[i + 1] = new_b
    new_solution.route[i + 2] = new_c

    new_solution.update_cost(user_destinations, user_flight_class)

    return new_solution

def add_destination(solution: Solution, domain: Domain, user_destinations: list[City], user_flight_class: FlightClass) -> Solution:
    new_solution = copy.deepcopy(solution)

    route_groups = sliding_tuples(new_solution.route)

    if not route_groups:
        return new_solution

    invalid_route_groups = [
        (a, b) for a, b in route_groups
        if a.flight_option.flight.arrival_airport.city != b.flight_option.flight.departure_airport.city
    ]

    if invalid_route_groups:
        a, b = random.choice(invalid_route_groups)

        new_selected_flight_option = SelectedFlightOption(domain, a.flight_option.flight.arrival_airport.city, b.flight_option.flight.departure_airport.city, user_destinations, user_flight_class)

        i = new_solution.route.index(a)

        new_solution.route.insert(i + 1, new_selected_flight_option)

    else:
        a, b = random.choice(route_groups)

        flight_options = [
            fo for fo in domain.flight_options
            if fo.flight.departure_airport.city == a.flight_option.flight.departure_airport.city
            and fo.flight.arrival_airport.city != a.flight_option.flight.arrival_airport.city
        ]

        if not flight_options:
            return new_solution

        new_destination = random.choice(flight_options).flight.arrival_airport.city

        new_a = SelectedFlightOption(domain, a.flight_option.flight.departure_airport.city, new_destination, user_destinations, user_flight_class)
        new_selected_flight_option = SelectedFlightOption(domain, new_destination, b.flight_option.flight.departure_airport.city, user_destinations, user_flight_class)

        i = new_solution.route.index(a)

        new_solution.route[i] = new_a
        new_solution.route.insert(i + 1, new_selected_flight_option)

    new_solution.update_cost(user_destinations, user_flight_class)

    return new_solution

def remove_destination(solution: Solution, domain: Domain, user_destinations: list[City], user_flight_class: FlightClass) -> Solution:
    new_solution = copy.deepcopy(solution)

    route_groups = sliding_tuples(new_solution.route, 3)

    if not route_groups:
        return new_solution

    invalid_route_groups = [
        (a, b, c) for a, b, c in route_groups
        if a.flight_option.flight.arrival_airport.city != b.flight_option.flight.departure_airport.city
        and b.flight_option.flight.departure_airport.city not in user_destinations
    ]

    if invalid_route_groups:
        a, _, c = random.choice(invalid_route_groups)
    else:
        a, _, c = random.choice(route_groups)

    new_ab = SelectedFlightOption(domain, a.flight_option.flight.departure_airport.city, c.flight_option.flight.arrival_airport.city, user_destinations, user_flight_class)

    i = new_solution.route.index(a)

    new_solution.route[i] = new_ab
    del new_solution.route[i + 1]

    new_solution.update_cost(user_destinations, user_flight_class)

    return new_solution

def switch_flight_class(solution: Solution, domain: Domain, user_destinations: list[City], user_flight_class: FlightClass) -> Solution:
    new_solution = copy.deepcopy(solution)

    selected_flight_option = random.choice(new_solution.route)
    i = new_solution.route.index(selected_flight_option)

    current_flight_class = new_solution.route[i].selected_flight_class
    available_flight_classes = [
        cl for cl in selected_flight_option.flight_option.flight.airline.available_classes
        if cl != current_flight_class
    ]

    if not available_flight_classes:
        return new_solution

    new_flight_class = random.choice(available_flight_classes)

    if (new_flight_class):
        new_solution.route[i].selected_flight_class = new_flight_class

    new_solution.update_cost(user_destinations, user_flight_class)

    return new_solution

def switch_airline(solution: Solution, domain: Domain, user_destinations: list[City], user_flight_class: FlightClass) -> Solution:
    new_solution = copy.deepcopy(solution)

    selected_flight_option = random.choice(new_solution.route)
    i = new_solution.route.index(selected_flight_option)

    reschedule_type = random.choice(list(RescheduleType))

    match reschedule_type:
        case RescheduleType.EARLIER_FLIGHT:
            flight_alternatives = [
                fo for fo in domain.flight_options
                if fo.flight.departure_airport == selected_flight_option.flight_option.flight.departure_airport
                and fo.flight.arrival_airport == selected_flight_option.flight_option.flight.arrival_airport
                and fo.flight != selected_flight_option.flight_option.flight
                and fo.departure < selected_flight_option.flight_option.departure
            ]

            if not flight_alternatives:
                return new_solution
    
            new_flight_option = max(flight_alternatives, key=lambda x: x.departure)

            new_solution.route[i].flight_option = new_flight_option
            new_solution.route[i].selected_flight_class = random.choice(new_flight_option.flight.airline.available_classes)

        case RescheduleType.LATER_FLIGHT:
            flight_alternatives = [
                fo for fo in domain.flight_options
                if fo.flight.departure_airport == selected_flight_option.flight_option.flight.departure_airport
                and fo.flight.arrival_airport == selected_flight_option.flight_option.flight.arrival_airport
                and fo.flight != selected_flight_option.flight_option.flight
                and fo.departure > selected_flight_option.flight_option.departure
            ]

            if not flight_alternatives:
                return new_solution
    
            new_flight_option = min(flight_alternatives, key=lambda x: x.departure)

            new_solution.route[i].flight_option = new_flight_option
            new_solution.route[i].selected_flight_class = random.choice(new_flight_option.flight.airline.available_classes)

    new_solution.update_cost(user_destinations, user_flight_class)

    return new_solution

def switch_departure(solution: Solution, domain: Domain, user_destinations: list[City], user_flight_class: FlightClass) -> Solution:
    new_solution = copy.deepcopy(solution)

    selected_flight_option = random.choice(new_solution.route)
    i = new_solution.route.index(selected_flight_option)

    reschedule_type = random.choice(list(RescheduleType))

    match reschedule_type:
        case RescheduleType.EARLIER_FLIGHT:
            flight_option_alternatives = [
                fo for fo in domain.flight_options
                if fo.flight == selected_flight_option.flight_option.flight
                and fo != selected_flight_option.flight_option
                and fo.departure < selected_flight_option.flight_option.departure
            ]

            if not flight_option_alternatives:
                return new_solution
            
            new_solution.route[i].flight_option = max(flight_option_alternatives, key=lambda x: x.departure)

        case RescheduleType.LATER_FLIGHT:
            flight_option_alternatives = [
                fo for fo in domain.flight_options
                if fo.flight == selected_flight_option.flight_option.flight
                and fo != selected_flight_option.flight_option
                and fo.departure > selected_flight_option.flight_option.departure
            ]

            if not flight_option_alternatives:
                return new_solution
            
            new_solution.route[i].flight_option = min(flight_option_alternatives, key=lambda x: x.departure)

    new_solution.update_cost(user_destinations, user_flight_class)

    return new_solution
