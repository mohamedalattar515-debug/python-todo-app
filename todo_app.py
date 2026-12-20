tasks =[]
print("Welcome to the To_Do List App ")
print()
print()

while True:
    print("choose an option:")
    print("1 : add a task")
    print("2 : show tasks")
    print("3 :delete task")
    print("4 : Exit")
    print("---------------------------")
    choice = int(input("Enter your choice (1-4): "))
    if choice == 1:
        value = input("inter a task: ")
        tasks.append(value)
        print("task added")
    elif choice == 2:
        if not tasks:
            print("No tasks added")
        else:
            print("your tasks: ")
            i = 1
            for x in tasks:
                print(i,x)
                i += 1
    elif choice == 3:
        if not tasks:
            print("No tasks added")
        else:
            print("your tasks: ")
            i = 1
            for x in tasks:
                print(i,x)
                i += 1
            tasks_number = int(input("Enter task number: "))
            if tasks_number>=1 and tasks_number<=len(tasks):
                deleted =tasks.pop(tasks_number-1)
                print(f"task deleted: {deleted}")
            else:
                print("Invalid task number")
    elif choice == 4:
        print("thank you for using this program")
        break
    else:
        print("Invalid choice: Try again")






