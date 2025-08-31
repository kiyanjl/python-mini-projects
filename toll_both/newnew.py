
tolls = {}
anothertoll={}
with open("toll.txt", 'r') as file:
    for line in file:
        first, second, price = line.strip().split(";")
        tolls[first] = second
        anothertoll[second]=first
print(tolls)
print(anothertoll)
for a in tolls:
    for b in anothertoll:
        if tolls[a]==anothertoll[b]:
            print(f"there is a way from {a} to {b}")

# route={}
# with open("routes.txt", 'r') as file2:
#     for line2 in file2:
#         start, stop = line2.strip().split(";")
#
#         toll_both=0
#         total=0
#         visited=set()
#         current=start
#         found=False