import os
from time import strftime
from tkinter import *
import time
from datetime import datetime

entries = []
current_mood = None

docs_dir = os.path.join(os.path.expanduser("~"), "Documents", "Mood Tracker")
os.makedirs(docs_dir, exist_ok=True)

session_start = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
log_path = os.path.join(docs_dir, f"Session_{session_start}.txt")


def sel_mood(event):
    global current_mood
    current_mood = event.widget.cget("text")
    print("Selected mood: ", current_mood)

def save():
    if current_mood is None:
        print("No mood selected")
    else:
        note = textbox.get("1.0", "end-1c")
        new_entry = f"{strftime('%H:%M.%d-%B-%Y ')}{current_mood} - {note}"
        entries.append(new_entry)
        with open(log_path, "a") as f:
            f.write(new_entry + "\n")
        print(entries)

def show_history():
    show_history_display.delete(0, END)
    for entry in entries:
        show_history_display.insert(END, entry)

def change_theme():
    global current_theme
    current_theme = (current_theme + 1) % len(themes)
    apply_theme(themes[current_theme])

def apply_theme(theme):
    window.config(
        bg=theme[0]
    )

    for btn in mood_buttons:
        btn.config(
            bg=theme[2],
            fg=theme[1],
            activebackground=theme[4],
            activeforeground=theme[3]
        )

    save_button.config(
        bg=theme[9],
        fg=theme[8],
        activebackground=theme[4],
        activeforeground=theme[3]
    )

    show_history_button.config(
        bg=theme[9],
        fg=theme[8],
        activebackground=theme[4],
        activeforeground=theme[3]
    )

    theme_button.config(
        bg=theme[9],
        fg=theme[8],
        activebackground=theme[4],
        activeforeground=theme[3]
    )

    textbox.config(
        bg=theme[7],
        fg=theme[5],
        insertbackground=theme[5]
    )

    show_history_display.config(
        bg=theme[7],
        fg=theme[6],
        selectbackground=theme[4],
        selectforeground=theme[1]
    )

    frame.config(
        bg=theme[0],
    )

    label.config(
        bg=theme[0],
        fg='white'
    )


window = Tk()

brown = ["#b08968", 'white', '#7f5539', '#583101', 'white', '#8a5a44', '#583101', '#ddb892', 'white', '#d69f7e']
pink = ["#f4acb7", "white", "#ff8fab", "#c9184a", "white", "white", "#b5179e", "#ffc2d1", "white", "#f7cad0"]
green = ["#d8e2dc", "#52796f", "#b7e4c7", "#40916c", "#ffffff", "#6b9080", "#3a5a40", "#eaf4ea", "#2f3e46", "#cad2c5"]
blue = ["#a9d6e5", "white", "#7ea8be", "#3d5a80", "white", "#5fa8d3", "#2b6cb0", "#dbeafe", "white", "#90cdf4"]

themes = [brown, pink, green, blue]

current_theme = 0

winframe_bg = brown[0]
button_fg = brown[1]
button_bg = brown[2]
active_button_fg = brown[3]
active_button_bg = brown[4]
textboxes_fg = brown[5]
listbox_fg = brown[6]
textboxes_bg = brown[7]
lowbtn_fg = brown[8]
lowbtn_bg = brown[9]

window.title("Mood Tracker")

window.configure(background=winframe_bg)

frame = Frame(window,
              bg=winframe_bg,
              )
frame.pack()

label = Label(frame,
              text="Pick Your Mood",
              font=("Ink Free", 20, "bold", "underline"),
              bg=winframe_bg,
              fg='white',)
label.pack()

mood_happy = Button(frame,
                    text="Happy",
                    font=("Rockwell", 10),
                    bg=button_bg,
                    fg=button_fg,
                    relief=FLAT,
                    activebackground=active_button_bg,
                    activeforeground=active_button_fg,)
mood_happy.bind("<Button-1>", sel_mood)
mood_happy.pack(side="left", padx=5)

mood_calm = Button(frame,
                   text="Calm",
                   font=("Rockwell", 10),
                   bg=button_bg,
                   fg=button_fg,
                   relief=FLAT,
                   activebackground=active_button_bg,
                   activeforeground=active_button_fg,
                   )
mood_calm.bind("<Button-1>", sel_mood)
mood_calm.pack(side="left", padx=5)

mood_tired = Button(frame,
                    text="Tired",
                    font=("Rockwell", 10),
                    bg=button_bg,
                    fg=button_fg,
                    relief=FLAT,
                    activebackground=active_button_bg,
                    activeforeground=active_button_fg,
                    )
mood_tired.bind("<Button-1>", sel_mood)
mood_tired.pack(side="left", padx=5)

mood_sad = Button(frame,
                  text="Sad",
                  font=("Rockwell", 10),
                  bg=button_bg,
                  fg=button_fg,
                  relief=FLAT,
                  activebackground=active_button_bg,
                  activeforeground=active_button_fg,
                  )
mood_sad.bind("<Button-1>", sel_mood)
mood_sad.pack(side="left", padx=5)

mood_angry = Button(frame,
                    text="Angry",
                    font=("Rockwell", 10),
                    bg=button_bg,
                    fg=button_fg,
                    relief=FLAT,
                    activebackground=active_button_bg,
                    activeforeground=active_button_fg,
                    )
mood_angry.bind("<Button-1>", sel_mood)
mood_angry.pack(side="left", padx=5)

mood_focused = Button(frame,
                      text="Focused",
                      font=("Rockwell", 10),
                      bg=button_bg,
                      fg=button_fg,
                      relief=FLAT,
                      activebackground=active_button_bg,
                      activeforeground=active_button_fg,
                      )
mood_focused.bind("<Button-1>", sel_mood)
mood_focused.pack(side="left", padx=5,pady=5)

mood_buttons = [mood_happy, mood_calm, mood_tired, mood_sad, mood_angry, mood_focused]

textbox = Text(window, height=5, width=18, font=("Times New Roman", 15), relief=GROOVE,fg=textboxes_fg, bg=textboxes_bg)
textbox.pack(pady=5)

save_button = Button(window, text="Save", command=save, font=('Ink Free',10,"bold"), width=12, bg=lowbtn_bg, fg=lowbtn_fg)
save_button.pack(pady=5)

show_history_button = Button(window, text="Show history", command=show_history, font=('Ink Free',10,"bold"), width=12, bg=lowbtn_bg, fg=lowbtn_fg)
show_history_button.pack(pady=5)

show_history_display = Listbox(window, height=8, width=40, font=("Times New Roman", 12), relief=GROOVE,fg=listbox_fg, bg=textboxes_bg)
show_history_display.pack(pady=5,padx=5)

theme_button = Button(window, text="Change Theme", command=change_theme, bg=button_bg,
                   fg=button_fg,
                   activebackground=active_button_bg,
                   activeforeground=active_button_fg,)
theme_button.pack()

window.mainloop()