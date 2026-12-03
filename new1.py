import tkinter as tk
from tkinter import ttk

# This code is generated based on general Python knowledge, not from the provided sources.
def calculate_results():
    try:
        math = float(entry_math.get())
        science = float(entry_sci.get())
        english=float(entry_eng.get())
        total = math + science+english
        label_total_val.config(text=str(total))
        # Equivalent to a "Card" visual for a single KPI
        label_status_val.config(text="Pass" if total >150 else "Fail")
    except ValueError:
        pass

root = tk.Tk()
root.title("Mini Marksheet")

# Input Section (Individual Fields)
tk.Label(root, text="Maths:").grid(row=0, column=0)
entry_math = tk.Entry(root)
entry_math.grid(row=0, column=1)

tk.Label(root, text="Science:").grid(row=1, column=0)
entry_sci = tk.Entry(root)
entry_sci.grid(row=1, column=1)

tk.Label(root, text="English:").grid(row=2, column=0)
entry_eng = tk.Entry(root)
entry_eng.grid(row=2, column=1)
# Action Button
btn = tk.Button(root, text="Calculate", command=calculate_results)
btn.grid(row=3, columnspan=2)

# Results Section (Mimicking "Card" visuals)
tk.Label(root, text="Total Marks:").grid(row=3, column=0)
label_total_val = tk.Label(root, text="0", font=("Arial", 12, "bold"))
label_total_val.grid(row=3, column=1)

tk.Label(root, text="Status:").grid(row=4, column=0)
label_status_val = tk.Label(root, text="-", fg="Navy blue")
label_status_val.grid(row=4, column=1)

root.mainloop()
