from vehicle import Bike, Car

def main():
    vehicles = [
        Car("KA-01-AB-1234", "Toyota", 2500, 5),
        Car("KA-07-GK-7777", "TATA", 1200, 4),
        Car("KA-05-EF-9012", "Hyundai", 2000, 7),
        Bike("KA-01-CD-5678", "Honda", 800, 160),
        Bike("KA-03-GH-3456", "Royal Enfield", 1200, 350),
    ]
    rental_days = [2, 4, 7, 10]

    print("=" * 40)
    print("VEHICLE RENTAL SYSTEM")
    print("=" * 40)

    for vehicle, days in zip(vehicles, rental_days):
        print(vehicle.display_details())
        print(f"Rental Days: {days}")
        print(f"Rental Amount: Rs. {vehicle.calculate_rental(days):.2f}")
        print("-" * 40)


if __name__ == "__main__":
    main()
