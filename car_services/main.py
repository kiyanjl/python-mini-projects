car_service={}
with open ("services.txt",'r') as file:
    for line in file:
        service,date,price=line.strip().split(",")
        new_date=date.strip().split("/")
        new_date=[str(x) for x in new_date]
        if new_date[1]>'12':
            bad_day=new_date[1]
            bad_month=new_date[0]
            new_date[1]=bad_month
            new_date[0]=bad_day
        new_date=new_date[2]+new_date[1]+new_date[0]
        print(new_date)
        if service not in car_service:
            car_service[service]={"d":set(),"p":set()}
        car_service[service]["d"].add(new_date)
        car_service[service]["p"].add(price)
print(car_service)
first={}
second={}
with open("test.txt","r") as tfile:
    for line in tfile:
        date,order=line.strip().split(",")
        t_date=date.strip().split("/")
        t_date=[str(x) for x in t_date]
        t_date=t_date[2]+t_date[1]+t_date[0]
        first[order]=t_date

with open("parameters2.txt","r") as pfile:
    for line in pfile:
        date1,p_order=line.strip().split(",")
        p_date=date1.strip().split("/")
        p_date=[str(x) for x in p_date]
        p_date=p_date[2]+p_date[1]+p_date[0]
        second[p_order]=p_date
def check(text):
    if text == "before":
        for ser, details in car_service.items():
            when = details["d"]  # Extract dates
            cost = details["p"]  # Extract prices
            for date in when:
                if date < first[order]:  # Compare each date
                    # Extract and format cost
                    cost_str = ", ".join(cost)
                    print(f"There was this operation before {date[:4]}-{date[4:6]}-{date[6:]}: {ser} with this price {cost_str}")
    elif text=="after":
        for ser, details in car_service.items():
            when = details["d"]  # Extract dates
            cost = details["p"]  # Extract prices
            for date in when:
                if date < first[order]:  # Compare each date
                    # Extract and format cost
                    cost_str = ", ".join(cost)
                    print(f"There was this operation after {date[:4]}-{date[4:6]}-{date[6:]}: {ser} with this price {cost_str}")
check(p_order)
check(order)