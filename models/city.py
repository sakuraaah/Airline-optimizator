from dataclasses import dataclass
from typing import Tuple

from enums.city_name import CityName

@dataclass
class City:
	name: CityName
	coordinates: Tuple[float, float]
