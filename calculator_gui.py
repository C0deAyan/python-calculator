import tkinter as tk

def on_click(symbol):
    current = entry_var.get()
    if symbol == "=":
        try:
            entry_var.set(str(eval(current)))
        except:
            entry_var.set("Error")
    else:
        entry_var.set(current + symbol)

def clear():
    entry_var.set("")

win = tk.Tk()
win.title("Python Calculator")
win.geometry("300x400")
win.config(bg="#1e1e1e")  # Dark background

entry_var = tk.StringVar()
entry = tk.Entry(win, textvariable=entry_var, font=("Arial", 20), bd=5, relief="ridge", justify="right", bg="#333", fg="white")
entry.pack(fill="both", ipadx=8, ipady=8, pady=10)

buttons_frame = tk.Frame(win, bg="#1e1e1e")
buttons_frame.pack()

buttons = [
    ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('/', 0, 3),
    ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('*', 1, 3),
    ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
    ('0', 3, 0), ('.', 3, 1), ('=', 3, 2), ('+', 3, 3)
]

for (text, row, col) in buttons:
    btn = tk.Button(buttons_frame, text=text, font=("Arial", 16), width=5, height=2,
                    bg="#444", fg="white", activebackground="#666", activeforeground="white",
                    command=lambda t=text: on_click(t))
    btn.grid(row=row, column=col, padx=5, pady=5)

clear_btn = tk.Button(buttons_frame, text="C", font=("Arial", 16), width=22, height=2,
                      bg="#b30000", fg="white", activebackground="#ff3333", activeforeground="white",
                      command=clear)
clear_btn.grid(row=4, column=0, columnspan=4, padx=5, pady=5)

win.mainloop()