from manager import TaskManager

def main():
    manager = TaskManager()
    while True:
        print("\n~~~My To Do List~~~\n 1. Add\n 2. View\n 3. Exit\n 4. Delete Task\n")
        choice = input()
        if choice == "1": 
            t = input("\nTask: ")
            d = input("Description: ")
            p = input("Priority: ").lower()
            manager.add_task(t,d,p)
            print("\nTask Added\n")

        elif choice == "2": 
            manager.show_tasks()

        elif choice == "3":
            print("Exiting...")
            break
        elif choice == "4":
            target_id = int(input(f"Which item would you like to remove?\n"))
            manager.delete_task(target_id)

        else: 
            print("That was not a valid choice")

        

if __name__ == "__main__":
    main()





