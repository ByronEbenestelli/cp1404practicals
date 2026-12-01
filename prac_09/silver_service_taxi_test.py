from silver_service_taxi import SilverServiceTaxi

silver_service_taxi = SilverServiceTaxi("Hummer", 200, 2)
print(silver_service_taxi)
silver_service_taxi.drive(18)
print(silver_service_taxi)
assert silver_service_taxi.get_fare() == 48.78
silver_service_taxi.start_fare()
silver_service_taxi.drive(32)
print(silver_service_taxi)
assert silver_service_taxi.get_fare() == 83.22
