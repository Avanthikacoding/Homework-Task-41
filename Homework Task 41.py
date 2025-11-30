from tkinter import *
from datetime import datetime

def calculate_age():
    birth_date = datetime(int(year_entry.get()), int(month_entry.get()), int(day_entry.get()))
    current_date = datetime.now()
    age = current_date.year - birth_date.year - ((current_date.month, current_date.day) < (birth_date.month, birth_date.day))
    result_label.config(text=f"Your Age is: {age} years")

root = Tk()
root.title("Age Calculator App")
root.geometry("400x300")

label = Label(root, text="Enter your Date of Birth:", font=("Arial", 14))
label.pack(pady=10)

day_label = Label(root, text="Day:")
day_label.pack()
day_entry = Entry(root)
day_entry.pack()

month_label = Label(root, text="Month:")
month_label.pack()
month_entry = Entry(root)
month_entry.pack()

year_label = Label(root, text="Year:")
year_label.pack()
year_entry = Entry(root)
year_entry.pack()

calculate_btn = Button(root, text="Calculate Age", command=calculate_age)
calculate_btn.pack(pady=10)

result_label = Label(root, text="", font=("Arial", 14))
result_label.pack()

root.mainloop()
