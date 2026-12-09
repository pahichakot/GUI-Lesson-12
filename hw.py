#Music Player
from tkinter import *

#Set up
root = Tk()
root.geometry("500x400")
root.title("Music Player")

#Label
title = Label(root, text = "Best of Ed Sheeran", font = ("Times New Roman", 20, "bold"), fg = "red")
title.pack(pady = 20)

#Label
now_playing = Label(root, text = "Now Playing...", font = ("Times New Roman", 16, "normal"))
now_playing.pack(pady = 10)

#Function
def chosen_song():
    song = listbox.get(listbox.curselection())
    now_playing.config(text = "Now Playing...'" + song + "'")

#Button
play = Button(root, text = "Play", command = chosen_song)
play.pack(pady = 10)

#Listbox
listbox = Listbox(root, width = 40, bg = "orange")

listbox.insert(END, "Perfect")
listbox.insert(END, "Galway Girl")
listbox.insert(END, "Eyes Closed")
listbox.insert(END, "Shape of You")
listbox.insert(END, "Bad Habits")

listbox.pack(pady = 20)

root.mainloop()