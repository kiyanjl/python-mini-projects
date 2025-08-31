official={}
sales={}
same=set()
with open("product.txt",'r') as file:
    for line in file:
        product,of_res=line.strip().split(" ")
        if product not in official:
            official[product] = set()
        official[product].add(of_res)
        # print(official)


with open ("resaler.txt",'r') as re_file:
    for line in re_file:
        product1,resaler=line.strip().split(" ")
        if product1 not in sales:
            sales[product1]=set()
        sales[product1].add(resaler)
    # print(sales)
print("list of suspicious sales: ")
for char in official:
    if char in sales:
        if official[char]!=sales[char]:
            print(char)
            # sale=list(sales[char])
            print(f"{char} and resel {sales[char]}")
            if len(sales[char])>2:
                print(f"{char} and resaller list are {sales[char][0]} and {sales[char][1]}")
            print(f"official reseller is :{official[char]}")

    # if official[char] not in sales[char]:
    #     print(f"{official[char]}is not in the reselers and here is saled by {', '.join(sales.get(char))}")


