from manager import TaskManager

def main():
    manager = TaskManager()
    while True:
        print("\n~~~My To Do List~~~\n 1. Add\n 2. View\n 3. Exit\n 4. Delete Task\n 5. Search Tasks\n")
        choice = input()
        if choice == "1": 
            t = input("\nTask: ")
            d = input("Description: ")
            p = input("Priority: ").lower()
            manager.add_task(t,d,p)
            print("\nTask Added\n")
        elif choice == "2": 
            in_loop = True
            matches = 0
            manager.show_tasks()
            while in_loop == True:
                try:
                    mark_complete = int(input(f"\nWhich task would you like to mark complete?\n"))
                    for task in manager.tasks:
                        if mark_complete == task.id:
                            print(task.id)
                            manager.taskComplete(mark_complete)
                            matches += 1
                            in_loop = False                          
                    if matches == 0:
                        print("That was not a valid choice\n")
                except:
                    in_loop = False
        elif choice == "3":
            print("Exiting...")
            break
        elif choice == "4":
            target_id = int(input(f"Which item would you like to remove?\n"))
            manager.delete_task(target_id)

        elif choice == "5":
            valid_filter = {"1": "Title", "2": "Description", "3":"Priority", "4":"Task ID", "none" : "None", "":"None"}
            while True:
                filter = input("Would you like to filter your Results? \n1. Title 2. Description 3. Priority 4. Task ID or None \n")
                if filter in valid_filter:
                    break
                print("That was not a valid choice\n")
            key = input(f"{filter} What would you like to look for?\n").lower()
            manager.search(key, valid_filter[filter])

        else: 
            print("That was not a valid choice")

        

if __name__ == "__main__":
    main()





