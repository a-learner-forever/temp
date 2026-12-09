
from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Message Box Examples")
root.geometry("350x350")

def info():
    messagebox.showinfo("Information", "Your file has been saved!")

def warning():
    messagebox.showwarning("Warning", "Low battery!")

def error():
    messagebox.showerror("Error", "Something went wrong!")

def ask_question():
    messagebox.askquestion("Question", "Do you like Python?")

def ask_ok_cancel():
    messagebox.askokcancel("Confirm", "Do you want to continue?")

def ask_yes_no():
    messagebox.askyesno("Confirmation", "Are you sure?")

Button(root, text="Show Info", command=info).pack(pady=5)
Button(root, text="Show Warning", command=warning).pack(pady=5)
Button(root, text="Show Error", command=error).pack(pady=5)
Button(root, text="Ask Question", command=ask_question).pack(pady=5)
Button(root, text="OK or Cancel", command=ask_ok_cancel).pack(pady=5)
Button(root, text="Yes or No", command=ask_yes_no).pack(pady=5)

root.mainloop()
