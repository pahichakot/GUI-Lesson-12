#Memorizer
from tkinter import *
from tkinter.filedialog import *

#Setup
root = Tk()
root.geometry("500x400")
root.title("Memorizer")

#Add item - Function
def add_item():
    entry = new_val.get()
    listbox.insert(END, entry)
    new_val.delete(0, END)

#Delete item - Function
def delete_item():
    #Curseselection - get whatever item clicked on by cursor
    item = listbox.curselection()
    if item:
        listbox.delete(item)

#Open file - Function
def open_file():
    f = askopenfile(title = "Open File")
    if f:
        listbox.delete(0, END)
        items = f.readlines()
        for item in items:
            listbox.insert(END, item.strip())      

#Save file - Function
def save_file():
    f = asksaveasfile(defaultextension = ".txt")
    if f:
        for item in listbox.get(0, END):
            print(item.strip(), file = f)
        listbox.delete(0, END)

#Save - Button
save_btn = Button(root, text = "Save", command = save_file)
save_btn.pack(pady = 10, padx = 20, side = LEFT)

#Add - Button
add_btn = Button(root, text = "Add", command = add_item)
add_btn.pack(pady = 10, padx = 20, side = RIGHT)

#New Value - Entry
new_val = Entry(root, width = 10)
new_val.pack(pady = 10, padx = 20)

#Delete - Button
del_btn = Button(root, text = "Delete", command = delete_item)
del_btn.pack(pady = 10, padx = 20)

#Open - Button
open_btn = Button(root, text = "Open", command = open_file)
open_btn.pack(pady = 10, padx = 20)

#Values - Listbox

#Create frame
frame = Frame(root)

#Create scrollbar
scrollbar = Scrollbar(frame, orient = "vertical")
scrollbar.pack(side = RIGHT, fill = Y)

#Create listbox
listbox = Listbox(frame, width = 70, yscrollcommand = scrollbar.set, bg = "red")
for i in range(1, 101):
    listbox.insert(END, "LIST" + str(i))

listbox.pack(side = LEFT, padx = 5)
scrollbar.config(command = listbox.yview)

frame.pack(side = RIGHT)


root.mainloop()