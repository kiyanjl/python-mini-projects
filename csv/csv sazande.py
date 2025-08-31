import csv

essential_items = set()
food = {}
second = {}

with open("NLFoodPricing.csv", 'r') as file:
    next(file)  # Skip the header line
    for line in file:
        Date, Place, Grocery_store, Food_item, E_O, price = line.strip().split(",")
        price = float(price)
        # Check if the food item is essential ('E')
        if E_O.strip() == 'E':
            essential_items.add(Food_item.strip())
        if Food_item in essential_items:
            if Food_item not in food:
                food[Food_item] = {"p": list(), "gs": list()}
            food[Food_item]["p"].append(price)
            food[Food_item]["gs"].append(Grocery_store)

minimum = {}
gs_mini = {}
# least=set()


def mintor():
    for current in food:
        prices = food[current]["p"]
        store = food[current]["gs"]
        # print(current)
        mini = min(prices)
        for name in store:
            if name not in second:
                second[name] = set()
            second[name].add((current, mini))

            def secondpart():

                for stor, items in second.items():
                    print(f"{stor} :")
                    for item, price in items:
                        print(f"  {item} {price:.2f}")
                    print()  # B
            secondpart()


def user(a):
    for current in food:
        if a.lower() == current.strip().lower():

            prices = food[current]["p"]
            store = food[current]["gs"]
            mini = min(prices)
            index = prices.index(mini)
            min_store = store[index]
            print(f"The lowest price for {user} is {mini:.2f} at {min_store}.")
            break
        else:
            print("not found")

# Sort the essential items alphabetically


# def esesntioal_optional():
print("Essential Items Set:", essential_items)
essential_items_sorted = sorted(essential_items)
print("Essential Food Items (Alphabetical Order):")
for item in essential_items_sorted:
    print(item)
d = input("continue?")
if d == "yes":
    mintor()

    b = input("Enter a food item to search for its minimum price: ")
    user(a=b)
