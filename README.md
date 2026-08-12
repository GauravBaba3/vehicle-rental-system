# Vehicle Rental System

## 1. Project Title
Vehicle Rental System

## 2. Project Overview
This is a small command-line Python project for a company that rents cars and bikes. It demonstrates core object-oriented programming (OOP) concepts without using a web framework, database, API, or GUI.

## 3. Problem Statement
A rental company needs to keep common information for many vehicles, store details unique to cars and bikes, show complete details, and calculate a rental amount for a selected number of days.

## 4. Project Objective
The objective is to model this problem with simple Python classes. The project avoids a large `if/elif` chain for vehicle types: the main program works with every object through the same methods.

## 5. Features
- Creates `Car` and `Bike` objects.
- Stores vehicle number, brand, and daily rental price.
- Stores seats for a car and engine capacity for a bike.
- Displays complete details.
- Calculates rental amounts with duration discounts.
- Validates important input values.
- Includes automated tests using Python's built-in `unittest` module.

## 6. Technologies Used
- Python 3
- Python standard library only: `abc` and `unittest`

## 7. Project Structure
```text
vehicle-rental-system/
├── vehicle.py
├── main.py
├── test_vehicle.py
├── README.md
└── .gitignore
```

## 8. Explanation of Every File

### `vehicle.py`
Contains the abstract parent class `Vehicle` and its child classes `Car` and `Bike`. It contains the data, validation, display logic, and rental calculation behavior.

### `main.py`
Creates example vehicles, stores them in a list, displays each one, and calculates its rental amount. It is the demonstration program.

### `test_vehicle.py`
Contains automated checks for object creation, calculations at each discount range, invalid rental days, and validation errors.

### `README.md`
Explains the project, design, files, classes, methods, rules, commands, and interview talking points.

### `.gitignore`
Tells Git not to track Python cache files or local virtual-environment folders. A virtual environment is not required for this project.

## 9. Classes

### `Vehicle`
`Vehicle` is the parent class for every rentable vehicle. It exists because cars and bikes share vehicle number, brand, daily rental price, rental-day validation, discount rules, and detail display behavior. It inherits from `ABC`, so it is an abstract class and cannot be created directly.

**Constructor:** `Vehicle(vehicle_number, brand, rental_price)`
- `vehicle_number`: non-empty registration/identification string.
- `brand`: non-empty manufacturer name.
- `rental_price`: positive daily price.
- It validates and stores shared data in `_vehicle_number`, `_brand`, and `_rental_price`.

### `Car`
`Car` inherits from `Vehicle` and adds the number of seats.

**Constructor:** `Car(vehicle_number, brand, rental_price, seats)`
- The first three values are sent to `Vehicle.__init__()` using `super()`.
- `seats` must be positive and is stored in `_seats`.

### `Bike`
`Bike` inherits from `Vehicle` and adds engine capacity.

**Constructor:** `Bike(vehicle_number, brand, rental_price, engine_capacity)`
- The first three values are sent to the parent constructor.
- `engine_capacity` must be positive and is stored in `_engine_capacity`.

## 10. Methods and Properties

### `Vehicle.vehicle_number`, `Vehicle.brand`, and `Vehicle.rental_price`
These are read-only properties. They take no parameters and return the corresponding common value. Other code, such as `display_details()` and the calculation helper, uses them instead of directly accessing the internal attributes.

### `Vehicle.vehicle_type`
This is an abstract property. It takes no parameters and must return a type name. `Car` returns `"Car"`; `Bike` returns `"Bike"`. It lets the parent display method show the correct type.

### `Vehicle.calculate_rental(days)`
This is an abstract method. It accepts `days` and returns the final rental amount. Each child implements it, so a caller can use `vehicle.calculate_rental(days)` for either type.

### `Vehicle.specific_details()`
This is an abstract method with no parameters. It returns one formatted line of type-specific data. `Car` returns its seats; `Bike` returns engine capacity. `display_details()` calls it.

### `Vehicle._calculate_discounted_amount(days)`
This internal helper accepts rental days and returns a rounded final amount. It validates the days, multiplies daily price by days, obtains the discount rate, and applies the discount. Both child classes reuse it, avoiding duplicated pricing code.

### `Vehicle._validate_rental_days(days)`
This internal static method accepts `days`. It returns nothing. It raises `ValueError` if days is zero or negative.

### `Vehicle._get_discount_rate(days)`
This internal static method accepts `days` and returns a decimal discount rate: `0.0`, `0.10`, or `0.15`.

### `Vehicle.display_details()`
This method takes no parameters and returns a multi-line string. It combines common properties with the result of `specific_details()`. `main.py` prints its return value.

### `Car.seats`
A read-only property with no parameters. It returns `_seats`.

### `Car.calculate_rental(days)`
Accepts rental days and returns the final car rental amount. It overrides the abstract parent method and calls the shared helper. Its existence means cars own their rental behavior and can later have car-specific rules without changing `main.py`.

### `Car.specific_details()`
Takes no parameters and returns `Number of Seats: ...` for the parent display method.

### `Bike.engine_capacity`
A read-only property with no parameters. It returns `_engine_capacity` in cc.

### `Bike.calculate_rental(days)`
Accepts rental days and returns the final bike rental amount. It overrides the parent method and uses the same clearly documented discount policy.

### `Bike.specific_details()`
Takes no parameters and returns `Engine Capacity: ... cc` for the parent display method.

### `main()` in `main.py`
Takes no parameters and returns nothing. It creates two cars and two bikes, puts them into `vehicles`, pairs them with `rental_days`, then prints details and calculated amounts. The `if __name__ == "__main__"` check calls it only when `main.py` is run directly.

### Test methods in `test_vehicle.py`
`setUp()` creates a fresh car and bike before each test. The remaining methods use `assertEqual` to check values and `assertRaises` to check errors. They return nothing; `unittest` reports pass or failure.

## 11. Important Variables
- `_vehicle_number`, `_brand`, `_rental_price`: internal shared data stored by `Vehicle`.
- `_seats`: internal car-only data.
- `_engine_capacity`: internal bike-only data.
- `vehicles`: list in `main.py` containing objects of different classes.
- `rental_days`: list of durations used in the demonstration.
- `days`: requested rental duration.
- `total`: price before discount.
- `discount_rate`: the applicable percentage as a decimal.

## 12. OOP Concepts Used

### Class and Object
`Car` and `Bike` are classes. `Car("KA-01-AB-1234", "Toyota", 2500, 5)` is an object.

### Inheritance
`class Car(Vehicle)` and `class Bike(Vehicle)` inherit common data and methods from `Vehicle`. This avoids repeating validation, properties, discount rules, and display logic.

### Encapsulation
Data is stored in underscore-prefixed attributes such as `_rental_price`. Read-only properties expose values safely. Validation happens during construction, so an invalid object is not created.

### Abstraction
`Vehicle` uses `ABC` and abstract methods. A generic vehicle must provide a type, rental calculation, and type-specific details. Creating `Vehicle` directly is prevented because it is incomplete.

### Polymorphism
The loop in `main.py` calls `vehicle.display_details()` and `vehicle.calculate_rental(days)` for every list item. The variable may hold either a `Car` or a `Bike`, and no type-checking chain is required.

### Method Overriding
`Car` and `Bike` each implement/override `vehicle_type`, `calculate_rental()`, and `specific_details()`. The shared current pricing rule is deliberately the same, but each class owns its implementation and can change independently later.

## 13. Rental Calculation and Pricing Rules
`rental_price` is the daily price. First calculate:

```text
base amount = daily rental price × rental days
```

Then apply one discount to the whole base amount:

| Rental duration | Discount |
|---|---:|
| 1–3 days | 0% |
| 4–7 days | 10% |
| 8 or more days | 15% |

For example, a car costing Rs. 2500 per day for 4 days costs Rs. 10,000 before discount. The 10% discount is Rs. 1,000, so the final amount is **Rs. 9,000.00**.

## 14. Validation Rules
- Vehicle number cannot be empty.
- Brand cannot be empty.
- Daily rental price must be greater than zero.
- Car seats must be greater than zero.
- Bike engine capacity must be greater than zero.
- Rental days must be greater than zero.

Invalid values raise `ValueError` with a clear message.

## 15. How `main.py` Works Step by Step
1. Imports `Car` and `Bike` from `vehicle.py`.
2. Creates four vehicle objects with different values.
3. Stores the mixed objects in one list.
4. Stores an example rental duration for each vehicle.
5. Loops through each vehicle and duration together using `zip()`.
6. Prints details from the inherited display method.
7. Calls the correct child object's `calculate_rental()` method polymorphically.

## 16. How Testing Works
The project uses the built-in `unittest` library, so no package installation is needed. Tests cover car and bike creation, all three pricing bands, invalid days, and each constructor validation category.

## 17. Run the Project
1. Install Python 3 if it is not already installed.
2. Open a terminal in the `vehicle-rental-system` folder.
3. Run:

```bash
python main.py
```

On systems where Python 3 is named differently, use:

```bash
python3 main.py
```

## 18. Run the Tests
From the project folder, run:

```bash
python -m unittest -v
```

or:

```bash
python3 -m unittest -v
```

## 19. Example Output
```text
VEHICLE RENTAL SYSTEM
========================================
Vehicle Type: Car
Vehicle Number: KA-01-AB-1234
Brand: Toyota
Daily Rental Price: Rs. 2500.00
Number of Seats: 5
Rental Days: 2
Rental Amount: Rs. 5000.00
----------------------------------------
Vehicle Type: Bike
Vehicle Number: KA-01-CD-5678
Brand: Honda
Daily Rental Price: Rs. 800.00
Engine Capacity: 160 cc
Rental Days: 4
Rental Amount: Rs. 2880.00
----------------------------------------
```
The real program continues with the other two demonstration vehicles.

## 20. Design Decisions
- One small module keeps the project easy to navigate.
- `Vehicle` holds only genuinely shared information and behavior.
- A list demonstrates mixed vehicle objects naturally.
- A single discount helper keeps pricing rules consistent and prevents duplication.
- `unittest` is used because it is included with Python.
- There is no database or user interface because they are outside this OOP assessment.

## 21. Possible Future Improvements
- Add availability status and booking dates.
- Add a `Truck` type with load capacity.
- Store vehicles in a file or database.
- Add customer and rental-record classes.
- Add an interactive command-line menu.
- Add currency formatting appropriate to the deployment locale.

## 22. Simple Interview Explanation
“I created an abstract `Vehicle` parent class for data all rental vehicles share: number, brand, and daily price. `Car` and `Bike` inherit it and add seats or engine capacity. The parent validates common values and contains the shared discount helper. Each child implements its own type name, extra details, and rental method. In `main.py`, I put cars and bikes in one list and call the same methods on each object. This demonstrates inheritance, abstraction, encapsulation, method overriding, and polymorphism while keeping the design small.”

# Interview Preparation

1. **Why is `Vehicle` the parent class?**  
   Cars and bikes share vehicle number, brand, daily price, validation, and display behavior. Keeping those in one parent class prevents repetition.

2. **Why do `Car` and `Bike` inherit from `Vehicle`?**  
   They are both kinds of vehicles, so they can reuse shared behavior and add only their own details.

3. **Where is inheritance used?**  
   In `class Car(Vehicle)` and `class Bike(Vehicle)`.

4. **Where is polymorphism used?**  
   In the `main.py` loop: the same `vehicle.calculate_rental(days)` call works for both a car and a bike.

5. **Where is method overriding used?**  
   Each child implements `vehicle_type`, `calculate_rental()`, and `specific_details()` required by `Vehicle`.

6. **Why is the rental calculation designed this way?**  
   Daily pricing is simple, and three duration bands make the discount rule clear and testable.

7. **Why is this better than one large class?**  
   A large class would mix unrelated car and bike fields and need type checks. Separate child classes keep responsibilities clear.

8. **How can a `Truck` be added?**  
   Create `class Truck(Vehicle)`, add a field such as load capacity, and implement `vehicle_type`, `specific_details()`, and `calculate_rental()`. The existing main loop can use it without a new `if/elif` branch.

9. **What is an abstract class here?**  
   `Vehicle` is abstract because it describes common vehicle behavior but is not a complete concrete vehicle by itself.

10. **Why use `ABC` and `@abstractmethod`?**  
    They ensure every new vehicle type provides its type, rental calculation, and specific details.

11. **What is encapsulation in this project?**  
    Values are kept in internal underscore attributes and exposed through properties. Validation protects the object when it is created.

12. **Why use `super()` in child constructors?**  
    It calls the parent constructor, so common validation and assignment are written once.

13. **Why are properties read-only?**  
    This small assessment only needs safe access after creation. It avoids extra setter complexity while demonstrating controlled access.

14. **Why is `_calculate_discounted_amount()` a helper method?**  
    Cars and bikes use the same current discount policy. The helper prevents duplicate formulas.

15. **Why do children still implement `calculate_rental()` if the rule is shared?**  
    The parent requires every concrete type to own its rental operation. This enables a future type-specific rule without changing callers or the parent interface.

16. **What happens for zero rental days?**  
    `_validate_rental_days()` raises `ValueError`, so no invalid rental amount is returned.

17. **What discount applies to exactly 7 days?**  
    The 10% discount applies. Eight days starts the 15% tier.

18. **What does `zip(vehicles, rental_days)` do?**  
    It pairs each vehicle with the duration at the same position so the loop can process both values together.

19. **Why use `unittest`?**  
    It is built into Python, readable for beginners, and verifies behavior automatically.

20. **What do the tests prove?**  
    They prove that object data is stored correctly, pricing tiers work, invalid days fail, and basic constructor validation works.

## 23. Final Verification Checklist
- [x] Project structure contains the required five files.
- [x] Imports and file names work together.
- [x] Inheritance, encapsulation, abstraction, overriding, and polymorphism are implemented naturally.
- [x] Daily rental calculation and all discount tiers work.
- [x] Basic validation raises `ValueError` for invalid values.
- [x] Automated tests are included.
- [x] This README documents every class, constructor, method, property, and important variable.
- [x] Source files contain no explanatory inline comments, commented-out code, placeholders, or TODOs.
- [x] No external framework, database, API, GUI, or third-party package is used.
- [x] The project remains small and suitable for a fresher interview.
