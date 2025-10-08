import random
from datetime import datetime, timedelta
from geopy.distance import geodesic
from typing import Tuple

from .constants import FLIGHT_CLASS_MULTIPLIERS, FLIGHT_DATE_RANGE_DAYS, PRICE_COEFFICIENT, PRICE_PER_MIN, TOTAL_FLIGHT_OPTIONS
from .helpers import get_random_date
from .mappings import AIRLINE_FLIGHT_CLASS_MAP, AIRPORT_POPULARITY_MAP, CITY_AIRPORT_MAP, CITY_COORDINATES

from enums.airline_name import AirlineName
from enums.city_name import CityName

from models.airline import Airline
from models.airport import Airport
from models.city import City
from models.flight_option import FlightOption
from models.flight import Flight

def generate_static_instances() -> Tuple[list[Airline], list[Airport], list[City]]:
    airlines: list[Airline] = [Airline(name, AIRLINE_FLIGHT_CLASS_MAP[name]) for name in AirlineName]
    cities: list[City] = [City(name, CITY_COORDINATES[name]) for name in CityName]
    airports: list[Airport] = []

    for city_name, airport_names in CITY_AIRPORT_MAP.items():
        city = next((c for c in cities if c.name == city_name), None)
        for airport_name in airport_names:
            airports.append(Airport(airport_name, city))

    return airlines, airports, cities

def generate_instances(total_flight_options: int = TOTAL_FLIGHT_OPTIONS) -> Tuple[list[Airline], list[Airport], list[City], list[FlightOption], list[Flight]]:
    airlines, airports, cities = generate_static_instances()

    flights: list[Flight] = []
    flight_options: list[FlightOption] = []

    flight_number_counter = {name: 100 for name in AirlineName}

    for _ in range(total_flight_options):
        departure_airport: Airport = random.choices(airports, weights=AIRPORT_POPULARITY_MAP.values())[0]

        arrival_airports = [a for a in airports if a.city != departure_airport.city]
        arrival_airport: Airport = random.choices(arrival_airports, weights=[AIRPORT_POPULARITY_MAP[a.name] for a in arrival_airports])[0]

        airline = random.choice(airlines)

        distance = geodesic(departure_airport.city.coordinates, arrival_airport.city.coordinates).km
        speed = random.randint(650, 850)
        flight_time = distance / speed * 60

        min_departure_date = datetime.now()
        max_departure_date = min_departure_date + timedelta(days=FLIGHT_DATE_RANGE_DAYS) - timedelta(minutes=flight_time)
        departure_date = get_random_date(min_departure_date, max_departure_date)
        arrival_date = departure_date + timedelta(minutes=flight_time)

        default_price = flight_time * PRICE_PER_MIN * random.uniform(1 / PRICE_COEFFICIENT, PRICE_COEFFICIENT)
        price_by_class = {c: FLIGHT_CLASS_MULTIPLIERS[c](default_price) for c in FLIGHT_CLASS_MULTIPLIERS if c in airline.available_classes}

        existing_flight = next((
            f for f in flights 
            if f.airline == airline and f.departure_airport == departure_airport and f.arrival_airport == arrival_airport
        ), None)

        if (existing_flight is None):
            flight_number = f"{airline.name.name}{flight_number_counter[airline.name]}"
            flight_number_counter[airline.name] += 1

            flight = Flight(flight_number, airline, departure_airport, arrival_airport)
            flights.append(flight)
        else:
            flight = existing_flight

        flight_option = FlightOption(flight, departure_date, arrival_date, price_by_class)
        flight_options.append(flight_option)

    return airlines, airports, cities, flight_options, flights
