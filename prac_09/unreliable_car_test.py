from prac_09.unreliable_car import UnreliableCar

unreliable_car = UnreliableCar("Ford", 10000000, 30)
total_tests = 0
while unreliable_car.fuel > 0:
    unreliable_car.drive(100)
    total_tests += 1
print(f"{total_tests} should be roughly 3 times a fully reliable car {10000000/100}")