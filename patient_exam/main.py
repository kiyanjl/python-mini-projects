glm = {}
with open("patlist.txt", 'r') as file:
    for line in file:
        id, time, glycemic, tempurt, heartbit = line.strip().split(" ")
        print(id, time, glycemic, tempurt, heartbit)
        if int(glycemic) > 200:
            # Use the patient ID (id) directly as the key, not a set of the id
            if id not in glm:
                glm[id] = []  # Initialize an empty list for the patient if not already present
            glm[id].append((time,glycemic))  # Append the glycemic value to the list for that patient
    print(glm)
    print(glm.keys())
    for current in glm:
        for time,glycemic_value in glm[current]:
            print(f"{current} {time} {glycemic_value}")