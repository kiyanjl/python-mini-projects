sales={}
with open("text.txt") as file :
    for line in file:
        id,date,name,product,quantity,price=line.strip().split(",")
        if product not in sales:
            sales[product]={"p":list(),"n":set()}
        sales[product]["p"].append(price)
        sales[product]["p"]=[float(x) for x in sales[product]["p"]]
        sales[product]["n"].add(name)
        sales[product]["qu"]=int(quantity)
print(sales)
print("total revenue by product : ")
last={}
for what , total in sales.items():
    summery=sum(total["p"])
    qu=total["qu"]
    nome=total["n"]
    sumup=qu*summery
    print(f"{what} : {sumup}")
    last[what]={"fp":sumup,"fn":nome}
maxi=max(last.items() ,key=lambda x:x[1]["fp"])
print(maxi)

