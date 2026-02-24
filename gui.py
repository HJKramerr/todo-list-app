from manager import TaskManager
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

root = ctk.CTk()
root.update_idletasks()
selected = None
popup_open = False

def center_window(window, width, height):
    window.update_idletasks()
    scaling = window.winfo_fpixels('1i') / 72
    screen_width = int(window.winfo_screenwidth() / scaling)
    screen_height = int(window.winfo_screenheight() / scaling)
    x= (screen_width - width) //2 
    y= (screen_height - height) //2
    window.geometry(f"{width}x{height}+{x}+{y}")

#Title
root.title("To Do List")
center_window(root, 900,600)

def refresh_tree(tasks=None):
    if tasks is None:
        tasks= manager.tasks
    current_rows = tree.get_children()
    tree.delete(*current_rows)
    task_complete = {True: complete_icon, False: incomplete_icon}
    for index, task in enumerate(tasks):
        if index % 2 == 0:
            rowtag = "evenrow"
        else: 
            rowtag = "oddrow"
        tree.insert("","end",tags=(rowtag,), image=task_complete.get(task.is_completed),values=(task.id, task.title, task.description, task.priority))

#Pop up window for Adding Tasks
def add_open_task():
    global popup_open
    if popup_open:
        return  
    def confirm_entry():
        title = Popup_TitleEntry.get()
        desc = PopUp_DescEntry.get("1.0", "end-1c")
        priority = Option_Menu.get()
        if title and desc:
            manager.add_task(title, desc, priority)
            TaskPopUp.destroy()
            refresh_tree()
        else:
            EntryFailedText.grid(column=1, row=2, sticky="e",padx=(0,10))      
    #Configure Fields
    TaskPopUp = ctk.CTkToplevel(master=root, height=300, width=600)
    popup_open = True
    TaskPopUp.attributes("-topmost", True)
    PopUp_DescEntry = ctk.CTkTextbox (master= TaskPopUp,height = 60, width=300)
    PopUp_DescLabel = ctk.CTkLabel (master= TaskPopUp, text="Description",font= ("Arial",16))
    Popup_TitleEntry = ctk.CTkEntry (master= TaskPopUp, height= 20, width= 300)
    Popup_TitleLabel = ctk.CTkLabel (master= TaskPopUp, text="Title", font= ("Arial", 16))
    Option_Menu = ctk.CTkOptionMenu (master=TaskPopUp, height=20, width=40, values=["High", "Medium","Low"])
    Option_Menu_Label = ctk.CTkLabel (master= TaskPopUp, text="Priority", font=("Arial", 16))
    confirm_btn = ctk.CTkButton (master=TaskPopUp, text="Confirm", height= 20, width=30, anchor="bottom", command=confirm_entry)
    EntryFailedText = ctk.CTkLabel (master= TaskPopUp, text="Entry Invalid",text_color="red", font=("Arial", 16))
    #Draw Elements
    center_window(TaskPopUp, 420, 170)
    TaskPopUp.title("Add Task")
    PopUp_DescLabel.grid(column=0, row=1, sticky="ne", padx=(10,0))
    PopUp_DescEntry.grid(column=1, row= 1, sticky="w", padx=10)
    Popup_TitleLabel.grid(column=0, row=0, sticky="e", pady=(10,0))
    Popup_TitleEntry.grid(column=1, row=0, sticky="w", padx=10, pady=(10, 0))
    Option_Menu.grid(column=1, row=2, sticky="w", padx=10)
    Option_Menu_Label.grid(column=0, row=2, sticky="e")
    confirm_btn.grid(column=1, row=3, sticky="e", padx= 10)

def write_selected(write=None):
    try:
        global selected
        selected = int(tree.item(tree.selection()[0], "values")[0])
    except:
        return

def del_selected():
    if selected == None:
        return
    else:
        manager.delete_task(selected)
        refresh_tree()

def mark_complete():
    if selected == None:
        return
    else:
        manager.taskComplete(selected)
        refresh_tree()

def Search(event=None): 
    Keyword = SearchBar.get()
    Filter = FilterBar.get()
    results = manager.search(Keyword, Filter)
    refresh_tree(results)   

#Elements
toolbar = ctk.CTkFrame(master=root, height=40)
AddTask = ctk.CTkButton(master=toolbar, text="Add Task", height=20, width=5, anchor="center", command=add_open_task)
DelTask = ctk.CTkButton(master=toolbar, text="Delete Task", height=20, width=5, anchor="center", command=del_selected)
MarkComplete = ctk.CTkButton(master=toolbar, text="Mark Complete", height=20, width=10, anchor="center", command=mark_complete)
SearchBar = ctk.CTkEntry (master=toolbar, placeholder_text = "Search" ,font=("Arial",16),height=20, width= 200)
FilterBar = ctk.CTkOptionMenu (master=toolbar,values=["Filter","Title", "Description", "Priority", "Task ID"], height=20, width=100)
SearchBar.bind("<Return>", Search)

#Load Image
big_image_complete = tk.PhotoImage(file="C:/Users/hunte/Documents/VSCode/PNG/complete.png")
big_image_incomplete = tk.PhotoImage(file="C:/Users/hunte/Documents/VSCode/PNG/incomplete.png")

complete_icon = big_image_complete.subsample(15, 15)
incomplete_icon = big_image_incomplete.subsample(15,15)

manager = TaskManager()
ctk.set_widget_scaling(1)
style = ttk.Style()

# Treeview Styles
ctk.set_appearance_mode("light")
style.theme_use("clam")
style.configure("Treeview.Heading", font=("Arial", 25, "bold"))
style.configure("Treeview", font=("Arial", 25))
style.configure("Treeview", 
                background="white", 
                foreground="black", 
                rowheight=60,
                borderwidth=2,
                fieldbackground="white")
style.configure("Treeview", indent=0)
style.map("Treeview", 
          background=[('selected', '#1f538d')])


tree = ttk.Treeview(root, columns=("ID", "Title", "Description", "Priority"), style="Treeview")
#Treeview Columns 
tree.heading("ID", text="ID")
tree.heading("Title", text="Title")
tree.heading("Description", text="Description")
tree.heading("Priority", text="Priority")
tree.column("#0", width=70, anchor="center", stretch=False)
tree.column("ID", width= 70, minwidth=40, stretch=False)
tree.column("Title", width=300, minwidth=75,stretch=False)
tree.column("Description", width=800, minwidth=400,stretch=True)
tree.column("Priority", width=150, minwidth=75, stretch=False)
tree.bind("<<TreeviewSelect>>", write_selected)


#Toolbar Styles


#Treeview Rows
tree.tag_configure("evenrow", background="white")
tree.tag_configure("oddrow", background=("#f2f2f2"))


#Display
toolbar.pack(fill="x", expand=False)
toolbar.pack_propagate(False)
tree.pack(fill="both", expand=True, padx=20, pady=20)
AddTask.pack(fill=None, expand=False, side="left", padx=5)
DelTask.pack(fill=None, expand=False, side="left", padx=5)
MarkComplete.pack(fill=None, expand=False, side="left", padx=5)
SearchBar.pack(fill=None, expand=False, side="right", padx=(0,10))
FilterBar.pack(fill=None, expand=False, side="right", padx=(0,10))




#Populate
refresh_tree()
print(tree.selection())
root.mainloop()
