players={}
final_score=[]
with open("bowling.txt",'r') as file:
    for line in file:
        surname,name,score=line.strip().split(";",2)
        score_list=score.strip().split(";")
        total=sum([int(num) for num in score_list])
        players[surname,name]=total
    for current in players:
        print(f"{current[0]} {current[1]} {players[current]}")
    for value in players:
        final_score.append(value)
    print(f"{max(final_score)[0]} {max(final_score)[1]} wins the game")


