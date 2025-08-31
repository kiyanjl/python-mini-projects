events={}
with open("anotheronetxt.txt",'r') as file:
    for line in file:
        plan,date=line.strip().split(";")
        events[plan]=date
        