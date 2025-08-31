official = {}

# Read products.txt and build the official dictionary
with open("product.txt", 'r') as file:
    for line in file:
        product, of_saler = line.strip().split(" ")
        if product not in official:
            official[product] = set()
        official[product].add(of_saler)

non_official = {}

# Read sales.txt and build the non_official dictionary
with open("sales.txt", 'r') as file2:
    for line2 in file2:
        product2, reseller = line2.strip().split(" ")
        if product2 not in non_official:
            non_official[product2] = set()
        non_official[product2].add(reseller)

print(official)
print()
print(non_official)

# Check for suspicious resellers
for product, official_resellers in official.items():
    if product in non_official:
        all_sellers = non_official[product]
        suspicious = False
        for reseller in all_sellers:
            if reseller not in official_resellers:
                print(f"For {product}, this seller {reseller} is suspicious.")
                suspicious = True
        if not suspicious:
            print(f"All resellers for {product} are authorized.")
    else:
        print(f"No sales recorded for product {product}.")

    # Print the official resellers for the product
    print(f"{product}'s official reseller(s): ", end="")
    for of_saler in official_resellers:
        print(of_saler, end=" ")
    print("\n")
