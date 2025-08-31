

# Dictionaries to store tolls and reverse tolls
tolls = {}
reverse = {}

# Reading the tolls file and populating dictionaries
with open("tolls.txt", 'r') as file:
    for line in file:
        start, connection, cost = line.strip().split(";")
        tolls[start] = (connection, float(cost))
        reverse[connection] = (start, float(cost))

print("Tolls Dictionary:", tolls)
print("Reverse Dictionary:", reverse)

# Function to calculate routes using tolls
def find_route(start, destination):
    current = start
    total_cost = 0
    toll_booths = 0
    visited = set()

    while current in tolls:
        next_stop, cost = tolls[current]
        total_cost += cost
        toll_booths += 1
        visited.add(current)
        if next_stop == destination:
            return toll_booths, total_cost
        current = next_stop
        if current in visited:  # Prevent infinite loops
            break

    return None  # If the destination is not reachable

# Reading the routes file
routes = {}
with open("routes.txt", 'r') as file_2:
    for line in file_2:
        start, destination = line.strip().split(";")
        routes[start] = destination

print("Routes Dictionary:", routes)

# Finding and printing routes
route_costs = {}
for start, destination in routes.items():
    result = find_route(start, destination)
    if result:
        toll_booths, total_cost = result
        print(f"{start}-{destination} route: {toll_booths} toll booths, total fare {total_cost:.2f} eur")
        route_costs[f"{start}-{destination}"] = total_cost
    else:
        print(f"{start}-{destination} route: not reachable")

# Finding the route with the lowest fare
if route_costs:
    cheapest_route = min(route_costs, key=route_costs.get)
    print(f"The route with the lowest fare is {cheapest_route} with a total fare of {route_costs[cheapest_route]:.2f} eur")
else:
    print("No routes are reachable.")
