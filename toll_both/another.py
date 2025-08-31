
tolls = {}
with open("toll.txt", 'r') as file:
    for line in file:
        first, second, price = line.strip().split(";")
        if first not in tolls:
            tolls[first] = {"second": second, "price": float(price)}

with open("routes.txt", 'r') as file2:
    for line2 in file2:
        start, stop = line2.strip().split(";")
        toll_both=0
        total=0
        visited=set()
        current=start
        found=False

        while current in tolls:
            next_stop=tolls[current]["second"]
            cost=float(tolls[current]["price"])
            if current in visited:
                break
            visited.add(current)
            total +=cost
            toll_both+=1
            if next_stop== stop:
                print(f"there is a route from {start} to {stop} with number of {toll_both} in the way "
                      f"and total cost of {total}")
                found=True
                break
            current=next_stop
        if not found:
            print(f"The route from {start} to {stop} is not reachable.")