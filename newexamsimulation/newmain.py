womens={}
alls={}
with open("test.txt",'r') as file:
    for line in file:
        name,surname,gender,nation,score=line.strip().split(" ",4)
        new_score=score.strip().split(" ")
        new_score=[float(x) for x in new_score]
        new_name=name+" "+surname
        alls[new_name]={"s":new_score,"n":nation}
        if gender=="F":
            womens[new_name]={"s":new_score,"n":nation}
fwinner={}
for curent in womens:
    fscore=womens[curent]["s"]
    nat=womens[curent]["n"]
    womens_sorted=sorted(fscore)
    womens_sorted=womens_sorted[1:4]
    womenwinner=(sum(womens_sorted))/len(womens_sorted)
    fwinner[curent]={"s":womenwinner,"n":nat}
print(fwinner)
final=0
# woman_winner=""
nati=""
woman_winner=max(fwinner.items(),key=lambda x:x[1]["s"])
print(f"{woman_winner[0]} with {woman_winner[1]["s"]:.2f}")
# for char in fwinner:
#     if fwinner[char]["s"]>final:
#         final=fwinner[char]["s"]
#         woman_winner=char
#         nati=fwinner[char]["n"]
# print(f"the winner is{woman_winner} with {final:.1f} {nati}")
best={}
final_winner={}
for nome in alls:
    nscore=alls[nome]["s"]
    fnaiton=alls[nome]["n"]
    f_nscore=sorted(nscore)
    final_nscore=f_nscore[1:-1]
    nfinal_nscore=(sum(final_nscore))/len(final_nscore)
    if fnaiton not in best:
        best[fnaiton]=list()
    best[fnaiton].append(nfinal_nscore)
    final_answer=sum(best[fnaiton])
    final_winner[fnaiton]=final_answer
finalist=0
done={}
i=0
# while i<=3:
sorted_winners=sorted(final_winner.items(),key=lambda  x:x[1],reverse=True)
for nationality , point in sorted_winners[0:3]:
    print(f"{nationality} -- total score : {point:.2f}")

