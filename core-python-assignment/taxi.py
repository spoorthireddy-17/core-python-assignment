def calculate(dist):
    base_fare = 50
    dist_fare = 10 * dist
    return base_fare + dist_fare

trips = []
n = int(input("Enter number of trips: "))

for i in range(n):
    d = int(input(f"Enter distance (in km) for trip {i+1}: "))
    trips.append(d)

total_fare = 0
for i, d in enumerate(trips, start=1):
    fare = calculate(d)
    total_fare += fare
    print(f"Trip {i}: ${fare}")

print(f"Total Fare: ${total_fare}")