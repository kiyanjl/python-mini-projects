car={}
with open("services.txt",'r') as file :
    for line in file :
        service,date,price=line.strip().split(",")
        newdate=date.strip().split("/")
        newdate=newdate[2]+newdate[1]+newdate[0]
        newdate=int(newdate)
        car[service]={"date":newdate,"price":int(price)}

test={}
para={}
with open("test.txt",'r') as tfile:
    for tline in tfile:
        tdate,torder=tline.strip().split(",")
        tdate=tdate.strip().split("/")
        tdate=tdate[2]+tdate[1]+tdate[0]
        tdate=int(tdate)
        with open("parameters2.txt",'r') as pfile:
            for pline in pfile:
                pdate,porder=pline.strip().split(",")
                pdate = pdate.strip().split("/")
                pdate = pdate[2] + pdate[1] + pdate[0]
                pdate = int(pdate)
                if torder:
                    print("Operations performed before 26/08/2018 are:")
                    for current in car:
                        if car[current]["date"]<tdate:
                            print(f"{current} with the price of {car[current]["price"]}")
                            test[current]=car[current]["price"]
                    maximum=(max(test.items(), key= lambda  x:x[1]))
                    print()
                    print(f"the highest one is {maximum[0]} with {maximum[1]} euros\n")

                if porder:
                    print("Operations performed after 26/08/2018 are:")
                    for char in car:
                        if car[char]["date"]>pdate:
                            print(f"{char} with the price of {car[char]["price"]}")
                            para[char]=car[char]["price"]
                    maximumi = (max(para.items(), key=lambda x: x[1]))
                    print()
                    print(f"the highest one is {maximumi[0]} with {maximumi[1]} euros\n")