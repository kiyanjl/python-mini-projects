tolls = {}
with open("tolls.txt", 'r') as file:
    for line in file:
        start, stop, cost = line.strip().split(";")
        cost = float(cost)
        tolls[start] = (stop, cost)

with open("routes.txt", 'r') as file_2:
    for line2 in file_2:
        starting, final = line2.strip().split(";")

        toll_both = 0
        total = 0
        visited = set()
        current = starting
        found = False  # Flag to track if the route is found

        while current in tolls:
            next_stop, price = tolls[current]
            if current in visited:  # Prevent infinite loops
                break
            visited.add(current)
            total += price
            toll_both += 1
            if next_stop == final:
                print(f"There is a way from {starting} to {final} with {toll_both} toll booths and the total cost is {total:.2f} EUR.")
                found = True
                break
            current = next_stop

        if not found:
            print(f"The route from {starting} to {final} is not reachable.")
