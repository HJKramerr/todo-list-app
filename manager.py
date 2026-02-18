from models import Task
import json


class TaskManager: 
    def __init__(self):
        self.tasks = []
        self.new_id=0
        self.load_from_file()
    
    def add_task(self,title, description, priority):
        self.new_id += 1
        new_task = Task(id=self.new_id, title=title, description=description, priority=priority)
        self.tasks.append(new_task)
        self.save_to_file()
    
    def show_tasks(self):
        if not self.tasks:
            print("Your list is currently empty.")
            return
        
        PRIORITY_MAP = {"high": 3, "medium": 2, "low": 1}
        sorted_tasks = sorted(
            self.tasks, 
            key= lambda task: PRIORITY_MAP.get(task.priority.lower(), 0),  
            reverse = True
            )

        for task in sorted_tasks:
            print(f"\n{task.id}. {task.title}, {task.description}, ({task.priority})")
    
    def delete_task(self, task_id):
        new_list = []
        for task in self.tasks:
            if task_id != task.id:
                new_list.append(task)
        if len(self.tasks) != len(new_list):
            print("Success")
            self.tasks = new_list
        else: 
            print("No items were removed")
        self.save_to_file()

    def save_to_file(self):
        data_to_save = []
        save_Id = {"id" : self.new_id}
        for item in self.tasks:
            task_list = {"id" : item.id, "title": item.title, "description" : item.description, "priority" : item.priority}
            data_to_save.append(task_list)
        with open("tasks.json", "w") as f:
            json.dump(data_to_save, f, indent=4)
        with open("Task_ID.json", "w") as g:
            json.dump(save_Id, g, indent=4)

    def load_from_file(self):
        try:
            with open("tasks.json", "r") as f:
                data = json.load(f)
            for item in data:
                t = Task(id=item["id"], title=item["title"], description=item["description"], priority=item["priority"])
                self.tasks.append(t)
        except FileNotFoundError:
            print("Starting Fresh!")
            
        try:
            with open("Task_ID.json", "r") as g:
                load_id = json.load(g)
            self.new_id = load_id["id"]
        except: 
            self.new_id = 0

        
