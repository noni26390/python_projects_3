# To do list

Task = []


def show_menu():
    print("\n---To Do List---")
    print = "1. Add tasks"
    print = "2. View tasks"
    print = "3. Delete tasks"
    print = "4. Exit"

def Add_tasks():
    task = input("Enter your task: ")
    Task.append(task)
    print(f"✅ task '{task}' added!")

def View_tasks():
    if not Task:
        print("There is not any tasks ") 

    else:
        print("\n Your Tasks")
        for i, task in enumerate(Task, starting=1):
            print(f"{i}. Task")

def delete_tasks():
    if not Task:
        print("No tasks to remove")
        return 
    
    View_tasks()
    choice = input("Enter the task no. to remove (or press 'c' to cancel it: )").strip()

    if choice.lower() == 'c':
        print("Removal canceled ")
        return
    





