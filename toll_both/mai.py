# Read tolls and build the graph
graph = {}
with open('tolls.txt', 'r') as tolls_file:
    for line in tolls_file:
        tollbooth1, tollbooth2, toll = line.strip().split(';')
        toll = float(toll)
        if tollbooth1 not in graph:
            graph[tollbooth1] = []
        graph[tollbooth1].append([tollbooth2, toll])

# Read routes
routes = []
with open('routes.txt', 'r') as routes_file:
    for line in routes_file:
        routes.append(line.strip().split(';'))

# Find the route with the lowest toll
min_cost = float('inf')
min_route_info = None

# Process each route
for start, destination in routes:
    to_visit = [[start, 0, []]]  # [current_tollbooth, total_cost, path]
    visited = []
    found_route = None

    while to_visit:
        current, cost, path = to_visit.pop(0)

        if current in visited:
            continue
        visited.append(current)
        path = path + [current]

        if current == destination:
            found_route = [len(path) - 1, cost, path]
            break

        if current in graph:
            for neighbor, toll in graph[current]:
                if neighbor not in visited:
                    to_visit.append([neighbor, cost + toll, path])

    # Print the result for this route
    if found_route:
        num_tolls, total_cost, path = found_route
        print(f"{start}-{destination} route: {num_tolls} toll booths, total fare {round(total_cost, 2)} eur")

        # Track the minimum toll route
        if total_cost < min_cost:
            min_cost = total_cost
            min_route_info = (start, destination, total_cost)
    else:
        print(f"{start}-{destination} route: not reachable")

# Print the minimum toll route
if min_route_info:
    start, destination, total_cost = min_route_info
    print(f"The route with the lowest fare is {start}-{destination} with a total fare of {round(total_cost, 2)} eur")
else:
    print("No reachable route found.")
