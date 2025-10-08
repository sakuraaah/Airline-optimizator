import random
from typing import Dict

from enums.flight_class import FlightClass
from enums.step_type import StepType

FLIGHT_CLASS_MULTIPLIERS = {
    FlightClass.ECONOMY: lambda eco: round(eco, 2),
    FlightClass.PREMIUM_ECONOMY: lambda eco: round(eco * random.uniform(1.2, 1.5), 2),
    FlightClass.BUSINESS: lambda eco: round(eco * random.uniform(1.5, 3.0), 2),
    FlightClass.FIRST_CLASS: lambda eco: round(eco * random.uniform(2.0, 5.0), 2),
}

FLIGHT_CLASS_VALUE = {
    FlightClass.ECONOMY: 0,
    FlightClass.PREMIUM_ECONOMY: 1,
    FlightClass.BUSINESS: 2,
    FlightClass.FIRST_CLASS: 3,
}

FLIGHT_DATE_RANGE_DAYS = 30

PRICE_COEFFICIENT = 5.0

PRICE_PER_MIN = 1.0

STEP_TYPE_WEIGHTS: Dict[StepType, int] = {
    StepType.SWAP_DESTINATIONS: 100,
    StepType.ADD_DESTINATION: 100,
    StepType.REMOVE_DESTINATION: 100,
    StepType.SWITCH_FLIGHT_CLASS: 100,
    StepType.SWITCH_AIRLINE: 100,
    StepType.SWITCH_DEPARTURE: 100,
}

TOTAL_FLIGHT_OPTIONS = 1000
