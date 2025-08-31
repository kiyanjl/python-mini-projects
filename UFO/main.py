import csv
first={}
second={}
with open("ufo_sightings.csv",'r') as file:
    next(file)
    for line in file:
        datetime, city, state, country, shape, duration,comments=line.strip().split(",")
        if country not in first:
            first[country]=set()
        first[country].add(shape)
        second[country]={"c":shape,"du":duration}
print(first)
maximim=max(first.items(),key=lambda x:x[1])
print(f"{maximim[0]}")
secmax=max(second.items(),key=lambda x:x[1]["du"])
print(f"{secmax[0]} in {secmax[1]["c"]} with {secmax[1]["du"]}")