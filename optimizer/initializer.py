import copy
import random

from enums.flight_class import FlightClass
from enums.step_type import StepType

from models.city import City
from models.domain import Domain
from models.flight_option import FlightOption
from models.selected_flight_option import SelectedFlightOption
from models.solution import Solution

from utils.constants import STEP_TYPE_WEIGHTS

def create_solution(domain: Domain, user_destinations: list[City], user_flight_class: FlightClass) -> Solution:
    routes = []

    start_destination = departure_destination, *desired_destinations = user_destinations

    while desired_destinations:
        arrival_destination = desired_destinations.pop(0)

        selected_flight_option = SelectedFlightOption(domain, departure_destination, arrival_destination, user_flight_class)
        routes.append(selected_flight_option)

        departure_destination = arrival_destination

    selected_flight_option = SelectedFlightOption(domain, departure_destination, start_destination, user_flight_class)
    routes.append(selected_flight_option)
        
    return Solution(routes)

def create_new_solution(solution: Solution, domain: Domain, user_flight_class: FlightClass) -> Solution:
    solution_destinations: list[City] = solution.get_destinations()

    selected_flight_option_key: int = random.choice(range(len(solution.route)))
    selected_flight_option: SelectedFlightOption = solution.route[selected_flight_option_key]

    available_step_types = STEP_TYPE_WEIGHTS.copy()

    if len(solution_destinations) <= 2:
        del available_step_types[StepType.REMOVE_DESTINATION]


    flight_option_alternatives: list[FlightOption] = [
        fo for fo in domain.flight_options
        if fo.flight == selected_flight_option.flight_option.flight and fo != selected_flight_option.flight_option
    ]

    if not flight_option_alternatives:
        del available_step_types[StepType.SWITCH_DEPARTURE]

    flight_alternatives: list[FlightOption] = [
        fo for fo in domain.flight_options
        if fo.flight.departure_airport == selected_flight_option.flight_option.flight.departure_airport and fo.flight.arrival_airport == selected_flight_option.flight_option.flight.arrival_airport and fo.flight != selected_flight_option.flight_option.flight
    ]

    if not flight_alternatives:
        del available_step_types[StepType.SWITCH_AIRLINE]

    selected_step_type: StepType = random.choices(list(available_step_types.keys()), weights=available_step_types.values())[0]

    match selected_step_type:
        case StepType.SWAP_DESTINATIONS:
            i, j = random.sample(range(len(solution_destinations)), 2)
            solution_destinations[i], solution_destinations[j] = solution_destinations[j], solution_destinations[i]

            new_solution = create_solution(domain, solution_destinations, user_flight_class)

        case StepType.ADD_DESTINATION:
            new_destination = random.choice(domain.cities)
            solution_destinations.insert(random.randrange(len(solution_destinations) + 1), new_destination)

            new_solution = create_solution(domain, solution_destinations, user_flight_class)

        case StepType.REMOVE_DESTINATION:
            del solution_destinations[random.randrange(len(solution_destinations))]

            new_solution = create_solution(domain, solution_destinations, user_flight_class)

        case StepType.SWITCH_FLIGHT_CLASS:
            new_solution = copy.copy(solution)

            current_flight_class = new_solution.route[selected_flight_option_key].selected_flight_class
            new_flight_class = random.choice([cl for cl in list(FlightClass) if cl != current_flight_class])

            new_solution.route[selected_flight_option_key].selected_flight_class = new_flight_class

        case StepType.SWITCH_AIRLINE:
            new_solution = copy.copy(solution)

            new_solution.route[selected_flight_option_key].flight_option = random.choice(flight_alternatives)

        case StepType.SWITCH_DEPARTURE:
            new_solution = copy.copy(solution)

            new_solution.route[selected_flight_option_key].flight_option = random.choice(flight_option_alternatives)

    return new_solution