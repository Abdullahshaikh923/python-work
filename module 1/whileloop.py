tasks=4
task_no = 1
complete=0
while task_no<=tasks:
    if task_no==1:
        next_task="make your bed"
    elif task_no==2:
        next_task="feed a pet"
    elif task_no==3:
        next_task="take out the trash"
    else:
        next_task="wash the dishes"
    answer=input(f"have you fineshed:{next_task}")
    if answer=="yes":
        complete+=1
        task_no+=1
        print("task completed")
    else:
        print("okay finish it")