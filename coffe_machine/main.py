MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def coffe(us_or):
    if us_or == "espresso":
        es_ingr = MENU["espresso"]["ingredients"]
        print(MENU["espresso"]["cost"])
        return {
            "water": es_ingr["water"],
            "coffee": es_ingr["coffee"],
            "cost": MENU["espresso"]["cost"],
        }
    elif us_or == "latte":
        la_ingr = MENU["latte"]["ingredients"]
        print(MENU["latte"]["cost"])
        return {
            "water": la_ingr["water"],
            "milk": la_ingr["milk"],
            "coffee": la_ingr["coffee"],
            "cost": MENU["latte"]["cost"],
        }
    elif us_or == "cappuccino":
        ca_ingr = MENU["cappuccino"]["ingredients"]
        print(MENU["cappuccino"]["cost"])
        return {
            "water": ca_ingr["water"],
            "milk": ca_ingr["milk"],
            "coffee": ca_ingr["coffee"],
            "cost": MENU["cappuccino"]["cost"],
        }
    else:
        print("Invalid coffee name. Please enter a valid option.")
        return {"water": 0, "milk": 0, "coffee": 0, "cost": 0}

def coins():
    coin = {
        "quarters": 0.25,
        "dimes": 0.10,
        "nickles": 0.05,
        "pennies": 0.01,
    }

    total = 0
    for co in coin:
        num = int(input(f"How many {co}: "))
        total += num * coin[co]
    print(f"Total inserted: ${total:.2f}")
    return total

# Main program
us_or = input("What would you like? (espresso/latte/cappuccino): ").lower()
coffee_details = coffe(us_or)  # Returns a dictionary with all details
cost = coffee_details["cost"]

if cost == 0:  # Handle invalid input
    exit("No valid coffee selected. Exiting.")

user_money = coins()
flag = True

while flag:
    if user_money >= cost:
        change = user_money - cost
        print(f"Here is your {us_or}. Enjoy!")
        if change > 0:
            print(f"Here is your change: ${change:.2f}")
        flag = False
    else:
        print("Sorry, that's not enough money. Money refunded.")
        user_money = coins()  # Ask for coins again if not enough money.
