from enum import Enum

class AirportName(Enum):
    # baltics
    RIX = "Riga International Airport (RIX)"
    VNO = "Vilnius International Airport (VNO)"
    TLL = "Tallinn Airport (TLL)"

    # london (multiple airports)
    LHR = "London Heathrow (LHR)"
    LGW = "London Gatwick (LGW)"
    STN = "London Stansted (STN)"
    LTN = "London Luton (LTN)"
    LCY = "London City Airport (LCY)"

    # paris (multiple airports)
    CDG = "Paris Charles de Gaulle (CDG)"
    ORY = "Paris Orly (ORY)"
    BVA = "Paris Beauvais–Tillé (BVA)"

    # berlin (multiple airports historically, but now 1 main)
    BER = "Berlin Brandenburg (BER)"

    # madrid
    MAD = "Madrid Barajas (MAD)"

    # rome (multiple airports)
    FCO = "Rome Fiumicino (FCO)"
    CIA = "Rome Ciampino (CIA)"

    # warsaw
    WAW = "Warsaw Chopin (WAW)"

    # prague
    PRG = "Prague Václav Havel (PRG)"

    # vienna
    VIE = "Vienna International (VIE)"

    # budapest
    BUD = "Budapest Ferenc Liszt (BUD)"

    # athens
    ATH = "Athens Eleftherios Venizelos (ATH)"

    # oslo
    OSL = "Oslo Gardermoen (OSL)"

    # stockholm (multiple airports)
    ARN = "Stockholm Arlanda (ARN)"
    NYO = "Stockholm Skavsta (NYO)"
    BMA = "Stockholm Bromma (BMA)"

    # copenhagen
    CPH = "Copenhagen Kastrup (CPH)"

    # helsinki
    HEL = "Helsinki Vantaa (HEL)"

    # dublin
    DUB = "Dublin Airport (DUB)"

    # brussels (multiple airports)
    BRU = "Brussels Airport (BRU)"
    CRL = "Brussels Charleroi (CRL)"

    # amsterdam
    AMS = "Amsterdam Schiphol (AMS)"