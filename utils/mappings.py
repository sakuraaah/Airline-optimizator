from typing import Dict, Tuple

from enums.airline_name import AirlineName
from enums.airport_name import AirportName
from enums.city_name import CityName
from enums.flight_class import FlightClass

AIRLINE_FLIGHT_CLASS_MAP: Dict[AirlineName, list[FlightClass]] = {
    AirlineName.BT: [
        FlightClass.ECONOMY,
        FlightClass.PREMIUM_ECONOMY
    ],
    AirlineName.EK: [
        FlightClass.ECONOMY,
        FlightClass.BUSINESS,
        FlightClass.FIRST_CLASS
    ],
    AirlineName.TK: [
        FlightClass.ECONOMY,
        FlightClass.BUSINESS
    ],
    AirlineName.FR: [
        FlightClass.ECONOMY
    ],
    AirlineName.W6: [
        FlightClass.ECONOMY
    ],
    AirlineName.LH: [
        FlightClass.ECONOMY,
        FlightClass.PREMIUM_ECONOMY,
        FlightClass.BUSINESS,
        FlightClass.FIRST_CLASS
    ],
    AirlineName.AF: [
        FlightClass.ECONOMY,
        FlightClass.PREMIUM_ECONOMY,
        FlightClass.BUSINESS
    ],
    AirlineName.KL: [
        FlightClass.ECONOMY,
        FlightClass.PREMIUM_ECONOMY,
        FlightClass.BUSINESS
    ],
    AirlineName.BA: [
        FlightClass.ECONOMY,
        FlightClass.PREMIUM_ECONOMY,
        FlightClass.BUSINESS,
        FlightClass.FIRST_CLASS
    ],
    AirlineName.SK: [
        FlightClass.ECONOMY,
        FlightClass.PREMIUM_ECONOMY,
        FlightClass.BUSINESS
    ],
}

AIRPORT_POPULARITY_MAP: Dict[AirportName, int] = {
    # baltics
    AirportName.RIX: 50,
    AirportName.VNO: 30,
    AirportName.TLL: 20,

    # london
    AirportName.LHR: 100,
    AirportName.LGW: 80,
    AirportName.STN: 60,
    AirportName.LTN: 40,
    AirportName.LCY: 20,

    # paris
    AirportName.CDG: 100,
    AirportName.ORY: 70,
    AirportName.BVA: 30,

    # berlin
    AirportName.BER: 90,

    # madrid
    AirportName.MAD: 80,

    # rome
    AirportName.FCO: 70,
    AirportName.CIA: 30,

    # warsaw
    AirportName.WAW: 60,

    # prague
    AirportName.PRG: 50,

    # vienna
    AirportName.VIE: 50,

    # budapest
    AirportName.BUD: 40,

    # athens
    AirportName.ATH: 50,

    # oslo
    AirportName.OSL: 40,

    # stockholm
    AirportName.ARN: 60,
    AirportName.NYO: 20,
    AirportName.BMA: 20,

    # copenhagen
    AirportName.CPH: 50,

    # helsinki
    AirportName.HEL: 40,

    # dublin
    AirportName.DUB: 50,

    # brussels
    AirportName.BRU: 40,
    AirportName.CRL: 20,

    # amsterdam
    AirportName.AMS: 80,
}

CITY_AIRPORT_MAP: Dict[CityName, list[AirportName]] = {
    CityName.RIGA: [
        AirportName.RIX
    ],
    CityName.VILNIUS: [
        AirportName.VNO
    ],
    CityName.TALLINN: [
        AirportName.TLL
    ],
    CityName.LONDON: [
        AirportName.LHR,
        AirportName.LGW,
        AirportName.STN,
        AirportName.LTN,
        AirportName.LCY
    ],
    CityName.PARIS: [
        AirportName.CDG,
        AirportName.ORY,
        AirportName.BVA
    ],
    CityName.BERLIN: [
        AirportName.BER
    ],
    CityName.MADRID: [
        AirportName.MAD
    ],
    CityName.ROME: [
        AirportName.FCO,
        AirportName.CIA
    ],
    CityName.WARSAW: [
        AirportName.WAW
    ],
    CityName.PRAGUE: [
        AirportName.PRG
    ],
    CityName.VIENNA: [
        AirportName.VIE
    ],
    CityName.BUDAPEST: [
        AirportName.BUD
    ],
    CityName.ATHENS: [
        AirportName.ATH
    ],
    CityName.OSLO: [
        AirportName.OSL
    ],
    CityName.STOCKHOLM: [
        AirportName.ARN,
        AirportName.NYO,
        AirportName.BMA
    ],
    CityName.COPENHAGEN: [
        AirportName.CPH
    ],
    CityName.HELSINKI: [
        AirportName.HEL
    ],
    CityName.DUBLIN: [
        AirportName.DUB
    ],
    CityName.BRUSSELS: [
        AirportName.BRU,
        AirportName.CRL
    ],
    CityName.AMSTERDAM: [
        AirportName.AMS
    ],
}

CITY_COORDINATES: Dict[CityName, Tuple[float, float]] = {
    CityName.RIGA: (56.9496, 24.1052),
    CityName.VILNIUS: (54.6872, 25.2797),
    CityName.TALLINN: (59.4370, 24.7536),
    CityName.LONDON: (51.5074, -0.1278),
    CityName.PARIS: (48.8566, 2.3522),
    CityName.BERLIN: (52.5200, 13.4050),
    CityName.MADRID: (40.4168, -3.7038),
    CityName.ROME: (41.9028, 12.4964),
    CityName.WARSAW: (52.2297, 21.0122),
    CityName.PRAGUE: (50.0755, 14.4378),
    CityName.VIENNA: (48.2082, 16.3738),
    CityName.BUDAPEST: (47.4979, 19.0402),
    CityName.ATHENS: (37.9838, 23.7275),
    CityName.OSLO: (59.9139, 10.7522),
    CityName.STOCKHOLM: (59.3293, 18.0686),
    CityName.COPENHAGEN: (55.6761, 12.5683),
    CityName.HELSINKI: (60.1699, 24.9384),
    CityName.DUBLIN: (53.3331, -6.2489),
    CityName.BRUSSELS: (50.8503, 4.3517),
    CityName.AMSTERDAM: (52.3676, 4.9041),
}
