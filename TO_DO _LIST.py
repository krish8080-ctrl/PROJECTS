def Tasks():
    task=[]
    print("WELCOME TO MY TASK MANAGEMENT APP")
    total_task = int(input("ENTER THE TOTAL NUMBER OF TASK YOU HAVE TO DONE ="))
    for i in range(1,total_task+1):
        task_name = input(f"ENTER THE TASK {i}=")
        task.append(task_name)

    print(f"TODAYS TASK ARE {task}")
    while True:
        try:
            operations = int(input("ENTER IF YOU WANT TO :\n1-ADD\n2-UPDATE\n3-DELETE\n4-VIEW\n5-EXIT\n"))
        except ValueError:
            print("Invalid input! Please enter a number from 1 to 5.")
            continue


        if operations == 1:
            add = input("WHICH TASK YOU WANT TO ADD :")
            task.append(add)
            print(f"YOUR TASK {add} HAS BEEN SUCCESFULLY ADDED")
        elif operations == 2:
            update = input("ENTER THE TASK NAME YOU WANT TO UPDATE")
            if update in task:
              new_task = input("ENTER THE NEW TASK")

              change_task = task.index(update)
              task[change_task] = new_task 
              print(f"YOUR TASK {new_task} HAS BEEN UPDATED SUCCESFULLY")

        elif operations == 3:
            delete = input("ENTER THE TASK WHICH YOU WANT TO DELETE :")
            if delete in task:
                delete1 = task.index(delete)
                del task[delete1]
                print(f"YOUR TASK {delete} HAS BEEN DELETED SUCCESFULLY")
        elif operations == 4:
            print(f"TOTAL TASK {task}")

        elif operations == 5:
            print("TASK MANAGEMANT APP CLOSED")
            break



Tasks()


                     
