import tkinter as tk
'''imports Tkinter module 
tk is an alias for easy access'''

#Button click handler
def press(v):
    entry.insert(tk.END, v)
    '''Called when a number or operator button is clicked
    insert the pressed value at the end of the entry widget'''
    #clear function
def clear():
    entry.delete(0, tk.END)
    '''clears the calculator screen
        deletes all characters from index 0 to end'''

def backspace():
    entry.delete(len(entry.get()) - 1, tk.END)
    '''deletes the last character from the entry widget'''
    #calculation function
def calc():
    try:
        result = eval(entry.get())
        '''entry.get()retrives the expression e.g.(2+6)
        eval() evaluates the string as a python expression'''
        entry.delete(0, tk.END)#clears the old expression
        entry.insert(0, result)#displays exception instead of crashing
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Invalid expression")
    '''handling invalid expression (e.g. 5++)
  display "exception" instead of crashing'''
        #main window creation
root=tk.Tk()#creates the main application window

root.title("calculator")#set title

root.configure(bg="lightgray")#sets background color

root.resizable(False,False)# disable resizing the windows

            #entry widget creation(display screen)
entry=tk.Entry(
                root,
                font=("Times new roman",20),
                bg="white",
                fg="black",
                bd=0,
                justify="right"

            )
'''text input feild
            acts as calculator display
            right-aligned for better calculator look'''
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)
#button labels
buttons=[
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','=','+'
]

#dynamic button creation
r=1
c=0
'''rows and column for grid layout'''
for b in buttons:
    cmd = calc if b == '=' else lambda x=b: press(x)
    '''if button is "=", call calc()
    else, call press() with the button value
    lambda x=b prevents late binding issues'''

    tk.Button(
        root,
        text=b,
        command=cmd,#these three lines creates a button widget
        font=("calibri",14), 
        width=5,
        height=2,
        bg="#ff9500" if b in "+-*/=" else "#3a3a3a",
        fg="white",
        bd=0
    ).grid(row=r, column=c, padx=6, pady=6)
    c+=1
    if c==4:
        r+=1
        c=0
        '''move to next row after 4 buttons'''
#clear button
tk.Button(
    root,
    text="clear",
    command=clear,
    font=("Calibri",14),
    width=5,
    height=2,
    bg="#ff3b3b",
    fg="white",
    bd=0
).grid(row=r, column=0, columnspan=4, pady=4)



'''clear the calculator display screen
        spans across all columns'''

tk.Button(
    root,
    text="⌫",
    command=backspace,
    font=("Calibri", 14),
    width=5,
    height=2,
    bg="#5856d6",
    fg="white",
    bd=0
).grid(row=r, column=2, columnspan=2, pady=4)

        #event loop
root.mainloop()
'''keeps the window running
        listens for user interactions'''
    





