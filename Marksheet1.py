import tkinter as tk
from tkinter import ttk


def calculate_results():
    try:
        math = float(entry_math.get())
        science = float(entry_sci.get())
        english = float(entry_eng.get())
        computer = float(entry_comp.get())

        total = math + science + english + computer
        percentage = (total / 400) * 100

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        elif percentage >= 35:
            grade = "E"
        else:
            grade = "F"

        passed = all(mark >= 35 for mark in (math, science, english, computer))
        status = "Pass" if passed else "Fail"

        label_total_val.config(text=f"{total:.0f}")
        label_percent_val.config(text=f"{percentage:.2f}%")
        label_grade_val.config(text=grade)
        label_status_val.config(text=status, fg="green" if status == "Pass" else "red")
        label_report_val.config(
            text=f"Total: {total:.0f} | Percentage: {percentage:.2f}% | Grade: {grade} | Status: {status}",
            justify="left",
            wraplength=300,
        )
    except ValueError:
        label_total_val.config(text="0")
        label_percent_val.config(text="0.00%")
        label_grade_val.config(text="-")
        label_status_val.config(text="Invalid", fg="red")
        label_report_val.config(text="Please enter valid numbers in all 4 subjects.")


root = tk.Tk()
root.title("4 Subject Marksheet")
root.geometry("420x420")

# Input Section
labels = ["Maths:", "Science:", "English:", "Computer:"]
entries = []

for i, subject in enumerate(labels):
    tk.Label(root, text=subject).grid(row=i, column=0, padx=10, pady=8, sticky="w")
    entry = tk.Entry(root, width=15)
    entry.grid(row=i, column=1, padx=10, pady=8)
    entries.append(entry)

entry_math, entry_sci, entry_eng, entry_comp = entries

btn = tk.Button(root, text="Calculate Report", command=calculate_results, width=20)
btn.grid(row=4, column=0, columnspan=2, pady=10)

# Result Section
tk.Label(root, text="Total Marks:").grid(row=5, column=0, padx=10, pady=5, sticky="w")
label_total_val = tk.Label(root, text="0", font=("Arial", 11, "bold"))
label_total_val.grid(row=5, column=1, padx=10, pady=5, sticky="w")

tk.Label(root, text="Percentage:").grid(row=6, column=0, padx=10, pady=5, sticky="w")
label_percent_val = tk.Label(root, text="0.00%", font=("Arial", 11, "bold"))
label_percent_val.grid(row=6, column=1, padx=10, pady=5, sticky="w")

tk.Label(root, text="Grade:").grid(row=7, column=0, padx=10, pady=5, sticky="w")
label_grade_val = tk.Label(root, text="-", font=("Arial", 11, "bold"))
label_grade_val.grid(row=7, column=1, padx=10, pady=5, sticky="w")

tk.Label(root, text="Status:").grid(row=8, column=0, padx=10, pady=5, sticky="w")
label_status_val = tk.Label(root, text="-", fg="navy", font=("Arial", 11, "bold"))
label_status_val.grid(row=8, column=1, padx=10, pady=5, sticky="w")

tk.Label(root, text="Report:", font=("Arial", 10, "bold")).grid(row=9, column=0, padx=10, pady=8, sticky="nw")
label_report_val = tk.Label(root, text="Result will appear here", justify="left", wraplength=220)
label_report_val.grid(row=9, column=1, padx=10, pady=8, sticky="w")

root.mainloop()
