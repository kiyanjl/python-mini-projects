# Write your solution here, DO NOT CREATE A NEW PROJECT
# WARNING: if you create a new project, your exam paper will not be collected
#                     and you will be required to attend the next exam session.
#
# WARNING: on Windows 10, (Italian keyboard) characters like [ ] { } must be
#                     created using ALTgr+è (e.g. for [ ) and NOT CTRL-ALT-è
#
# WARNING: on macOS, you must use CTRL-C and CTRL-V inside the virtual
#                     machine and NOT command-C command-V
#
# if your keyboard is damaged, you can use the mouse to copy/paste 
#                     special characters such as [ ] { } < > from this text.

STUDENT_NAME = "substitute with your name"

print("Exam of " + STUDENT_NAME)

# Write here your solution:

# Write your solution here, DO NOT CREATE A NEW PROJECT
# WARNING: if you create a new project, your exam paper will not be collected
#                     and you will be required to attend the next exam session.
#
# WARNING: on Windows 10, (Italian keyboard) characters like [ ] { } must be
#                     created using ALTgr+è (e.g. for [ ) and NOT CTRL-ALT-è
#
# WARNING: on macOS, you must use CTRL-C and CTRL-V inside the virtual
#                     machine and NOT command-C command-V
#
# if your keyboard is damaged, you can use the mouse to copy/paste 
#                     special characters such as [ ] { } < > from this text.

STUDENT_NAME = "substitute with your name"

print("Exam of " + STUDENT_NAME)

# Write here your solution:
athlet={}
country={}
with open("test.txt",'r') as file:
    for line in file:
        name,surname,gender,nation,scores=line.strip().split(" ",4)
        scores=scores.strip().split(" ")
        scores=[float(x) for x in scores]
        fullname=name+" "+surname
        new_score=sorted(scores)
        final=new_score[1:-1]
        sumup=(sum(final))
        if nation not in country:
            country[nation]=set()
        country[nation].add(sumup)
        finalscore=sumup/len(final)
        athlet[fullname]={"g":gender,"n":nation,"s":finalscore}

print(athlet)

femalewinner=""
highest=0
for char,detail in athlet.items():
    if detail["g"]=="F":
        if detail["s"]>highest:
            highest=detail["s"]
            femalewinner=char
            print(f"womens winner is{char} with {highest:.1f}")
for curent in country:
    summery=sum(country[curent])
    country[curent]=summery
    print(f"{curent} and the score is {summery}")

soretd_final=sorted(country.items(),key=lambda item: item[1],reverse=True)
for names,done in soretd_final [:3]:
    print(f"{names} and {done}")
