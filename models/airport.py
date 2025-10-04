from dataclasses import dataclass

from .city import City

from enums.airport_name import AirportName

@dataclass
class Airport:
	name: AirportName
	city: City
