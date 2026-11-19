print("===ATM cash dispencer===")
serving= True
while serving:
    name = "Abdullah"
    amount=750
    print(name)
    notes=[100,50,10,5]
    i= 0
    while i<4:
        count= amount//notes[i]
        if count>0:
            print(count,notes[i])
            amount=amount%notes[i]
        i+=1
    again= "no"
    if again.lower()!="yes":
            serving=False 