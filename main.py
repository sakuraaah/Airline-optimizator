from utils.generator import generate_instances

if __name__ == "__main__":
    print("generating instances...")

    airlines, airports, cities, flight_options, flights = generate_instances()

    print("Available destinations:")

    for i, city in enumerate(cities):
        print(i, city.name.name)

    destination_input = input("Enter destination numbers (separated by space): ")
    destinations = [c for i, c in enumerate(cities) if i in destination_input.split()]
    