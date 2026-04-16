import json

def menu():
    print(""" 
    ==============================
            Task Checklist
    ==============================
    
    Please choose an option:
    
    1. View all tasks
    2. Add task
    3. Delete task
    4. Mark task as completed
    5. View completed tasks
    6. Exit
    
    """)


    while True:
        try:
            option = int(input(""))
            if(1 <= option <=6):
                return option
            else:
                print(f"{option} is not a valid option.\n")
        except ValueError:
            print("Enter a valid option.\n")



def viewtasks(tasks):
    print("-----------------------------\n")
    if not tasks:
        print("No current tasks.")
        return
    else:
        for task in tasks:
            if task["done"]:
                a = "✅"
            else:
                a = "❌"

            print(f"\nTask: {task['Task name']} ; Status: {a}\n")
    print("-----------------------------\n")

def addtask(tasks):
    name = input("Enter task name: ")
    tasks.append({"Task name": name, "done": False})


def deletetask(tasks):
    name = input("Enter task name: ")
    for task in tasks:
        if task["Task name"].upper() == name.upper():
            tasks.remove(task)
            print("Task deleted.")
            break
    else:
        print("Task not found")


def marktask(tasks):
    name = input("Enter task name: ")
    for task in tasks:
        if task["Task name"].upper() == name.upper():
            task["done"]=True
            print("Task marked as completed.")
            break
    else:
        print("Task not found.")

def viewcompleted(tasks):
    if not tasks:
        print("No completed tasks.")
    else:
        for task in tasks:
            if task["done"]==True:
                print(f"{task['Task name']} : ✅\n")


def load_tasks():
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        tasks = []
    return tasks

def save_tasks(tasks):
    with open("tasks.json", "w") as f:
        json.dump(tasks, f, indent=4)



def main():
    tasks = load_tasks()

    while True:
        choice = menu()
        if choice == 1:
            viewtasks(tasks)
        elif choice == 2:
            addtask(tasks)
            save_tasks(tasks)
        elif choice == 3:
            deletetask(tasks)
            save_tasks(tasks)
        elif choice == 4:
            marktask(tasks)
            save_tasks(tasks)
        elif choice == 5:
            viewcompleted(tasks)
        elif choice == 6:
            print("Goodbye")
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()