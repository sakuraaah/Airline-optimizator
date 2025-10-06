import time
from typing import Tuple

from .initializer import create_solution, create_new_solution

from enums.flight_class import FlightClass

from models.city import City
from models.domain import Domain
from models.solution import Solution

def LAHC(domain: Domain, user_destinations: list[City], user_flight_class: FlightClass, L=100, max_time=10) -> Tuple[Solution, Solution]:
    best = i = initial = create_solution(domain, user_destinations, user_flight_class)
    best.calculate_cost(user_destinations, user_flight_class)
    
    history = [i.cost] * L
    k = 0
    start = time.time()

    while not STOP_CRITERION_HOLDS(start, max_time):
        k %= L

        j = create_new_solution(i, domain, user_flight_class)
        j.calculate_cost(user_destinations, user_flight_class)

        if j.cost < best.cost:
            best = j

            print("Best solution updated")
            print(repr(best))

        if j.cost < i.cost or j.cost < history[k]:
            i = j

            print("Current solution updated")
            print(repr(i))

        history[k] = j.cost
        k += 1

    return best, initial

def STOP_CRITERION_HOLDS(start_time, max_time):
    return time.time() - start_time > max_time
