class ParkingLot:

    def __init__(self):
        self.rates = {
            "bike": 20,
            "car": 50,
            "truck": 100
        }

    def calculate_fee(self, vehicle, hours):
        vehicle = vehicle.lower().strip()

        if vehicle not in self.rates:
            raise ValueError("Invalid vehicle type")

        if hours <= 0:
            raise ValueError("Hours must be greater than zero")

        fee = self.rates[vehicle] * hours

        return fee

def main():
    parking = ParkingLot()

    print("--- PARKING FEE CALCULATOR ---")
    print("Vehicle types: Bike, Car, Truck")

    try:
        vehicle = input("Enter vehicle type: ")
        hours = float(input("Enter parking hours: "))

        fee = parking.calculate_fee(vehicle, hours)

        print("\n--- PARKING RECEIPT ---")
        print("Vehicle:", vehicle.title())
        print("Parking Hours:", hours)
        print("Total Fee: Rs.", fee)

    except ValueError as error:
        print("Error:", error)

if __name__ == "__main__":
    main()
