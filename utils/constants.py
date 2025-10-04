import random

from enums.flight_class import FlightClass

CLASS_MULTIPLIERS = {
    FlightClass.ECONOMY: lambda eco: round(eco, 2),
    FlightClass.PREMIUM_ECONOMY: lambda eco: round(eco * random.uniform(1.2, 1.5), 2),
    FlightClass.BUSINESS: lambda eco: round(eco * random.uniform(1.5, 3.0), 2),
    FlightClass.FIRST_CLASS: lambda eco: round(eco * random.uniform(2.0, 5.0), 2),
}

FLIGHT_DATE_RANGE_DAYS = 30

PRICE_COEFFICIENT = 5.0

PRICE_PER_MIN = 1.0

TOTAL_FLIGHT_OPTIONS = 1000
