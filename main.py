from models.domain import Domain

if __name__ == "__main__":
    print("generating instances...")

    domain = Domain()

    print("Available destinations:")

    for i, city in enumerate(domain.cities):
        print(i, city.name.name)

    destination_input = input("Enter destination numbers (separated by space): ")
    destinations = [c for i, c in enumerate(domain.cities) if i in destination_input.split()]
    