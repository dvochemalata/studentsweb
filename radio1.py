import tkinter as tk


def show_selection():
    result_label.config(text=f"Selected: {choice.get()}")


root = tk.Tk()
root.title("Radio Button Example")
root.geometry("500x350")

choice = tk.StringVar(value="Java")

tk.Label(root, text="Choose a language:").pack(anchor="w", padx=10, pady=(10, 0))

tk.Radiobutton(
    root, text="Python", variable=choice, value="Python"
).pack(anchor="w", padx=10)
tk.Radiobutton(
    root, text="Java", variable=choice, value="Java"
).pack(anchor="w", padx=10)


tk.Button(root, text="Submit", command=show_selection).pack(pady=5)

result_label = tk.Label(root, text=f"Selected: {choice.get()}")
result_label.pack(padx=10, pady=(20, 70))

root.mainloop()
