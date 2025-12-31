import tkinter as tk
'''imports tk inter module 
tk is an alias for easy acess'''

# button click handlers
def press(v):
    entry.insert(tk.END, v)
    '''called when a number or operator button is clicked
    inserts the pressed value at the end of the entry widget'''

def clear():
    entry.delete(0, tk.END)
    '''called when clear button is clicked
    deletes all text from the entry widget'''

def backspace():
    text = entry.get()
    if text:
        entry.delete(len(text)-1, tk.END)
    '''called when backspace button is clicked
    deletes the last character from the entry widget'''

def calc():
    try:
        result = eval(entry.get())
        '''entry.get retrieves the expression (eg 5+3)
        eval evaluates the string as a python expression'''
        entry.delete(0, tk.END)  # clears the screen
        entry.insert(0, result)  # displays the result
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "invalid expression")
        '''handles invalid expressions eg(5++)
        displays appropriate message instead of crashing'''

# main window creation
root = tk.Tk()  # creates main application window
root.title("Calculator")  # sets window title
root.config(bg="#1e1e1e")  # sets background color
root.resizable(False, False)  # prevents window resizing

# entry widget (displaying screen) for displaying input and output
entry = tk.Entry(
    root,
    font=("times new roman", 20),
    bg="#2d2d2d",
    fg="#ffffff",
    bd=0,
    justify="right"
)
'''text input field
acts as the calculator display
right aligned for better calculation look'''

entry.grid(row=0, column=0, columnspan=4, padx=10, pady=12, ipady=10)
'''places entry at top
columnspan 4 to span across all columns'''

# button labels (added '⌫' for backspace)
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+',
]
'''represents calculator buttons 
stored in a list to reduce repetitive code'''

# dynamic button creation
r = 1
c = 0
'''rows and columns counters for grid layout'''

for b in buttons:
    if b == "=":
        cmd = calc
    else:
        cmd = lambda x=b: press(x)
    '''if button is '=' call calc function
    otherwise call press with button value
    lambda x=b prevents late binding issue'''

    tk.Button(
        root,
        text=b,
        command=cmd,
        font=("calibri", 14),
        width=5,
        height=2,
        bg="#ff9500" if b in {'/', '*', '-', '+', '='} else "#3a3a3a",
        fg="#ffffff",
        bd=0,
    ).grid(row=r, column=c, padx=6, pady=6)

    c += 1
    if c == 4:
        r += 1
        c = 0
    '''moves to next row after 4 buttons'''

# backspace and clear row
# place Backspace (⌫) and Clear (C) side by side spanning two columns each
tk.Button(
    root,
    text='⌫',  # you can use 'DEL' if you prefer
    command=backspace,
    font=("calibri", 14),
    bg="#ffcc00",
    fg="#000000",
    bd=0,
    width=11,
    height=2,
).grid(row=r, column=0, columnspan=2, padx=6, pady=6)

tk.Button(
    root,
    text='C',
    command=clear,
    font=("calibri", 14),
    bg="#ff3b30",
    fg="#ffffff",
    bd=0,
    width=11,
    height=2,
).grid(row=r, column=2, columnspan=2, padx=6, pady=6)

root.mainloop()  # starts the GUI event loop
'''keeps the window running
'''