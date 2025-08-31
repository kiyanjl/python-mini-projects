servises={}
def hotel (a):
    try:
        with open(a,'r') as file:
            for line in file:
                try:
                    name,type,price,date=line.strip().split(";")
                except ValueError:
                    print("Error:Invalid Data Format In File")
                if type not in servises:
                    servises[type]=set()
                servises[type].add(price)
            for current in servises:
                total=sum(float(x) for x in servises[current])
                print(f"services:{current} and the amount is {total}")


    except FileNotFoundError:
        print("Error:File Not Found")

a=input("enter the whole name of txt file: ")
print(hotel(a))