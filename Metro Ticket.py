stations = { "A": 0, "B": 5, "C": 12, "D": 20 }
print("--- Metro Ticket Counter ---")
print("Stations: A, B, C, D")
source = input("From Station: ").upper()
dest = input("To Station: ").upper()
if source in stations and dest in stations:
# Get the numbers associated with the stations
    dist1 = stations[source]
    dist2 = stations[dest]
    # LOGIC: We use abs() (Absolute Value).
    # Whether you go A->D or D->A, distance is always positive!
    distance = abs(dist2 - dist1)
    # Our Rule: Rs. 5 per kilometer
    fare = distance * 5
    print(f"\n--- TICKET ---")
    print(f"Route: {source} -> {dest}")
    print(f"Distance: {distance} KM")
    print(f"Fare: Rs.{fare}")
else:
    print("One of those stations is wrong. Please check the map!")
