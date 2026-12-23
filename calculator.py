import tkinter as tk

root = tk.Tk()
root.title("my calculator")
root.configure(bg="lightgreen")
root.geometry("400x350")

tk.Label(root, text="Type The Values", bg="pink", font=("Arial", 16, "bold")).pack(pady=10)

result_label = tk.Label(root, text="", bg="lightgreen", fg="purple", font=("Arial", 12, "bold"))
result_label.pack(pady=8)

entry_1 = tk.Entry(root, bg="yellow", fg="red", font=("Arial", 12, "bold"))
entry_1.pack(pady=6)

entry_2 = tk.Entry(root, bg="white", fg="red", font=("Arial", 12, "bold"))
entry_2.pack(pady=6)

def get_nums():
    try:
        return float(entry_1.get().strip()), float(entry_2.get().strip())
    except ValueError:
        result_label.config(text="Enter valid numbers in both boxes.")
        return None

def calc(op):
    vals = get_nums()
    if not vals:
        return
    a, b = vals
    if op == "+":
        res = a + b
    elif op == "-":
        res = a - b
    elif op == "*":
        res = a * b
    elif op == "/":
        if b == 0:
            result_label.config(text="Cannot divide by zero.")
            return
        res = a / b
    result_label.config(text=f"Result: {res}")

for text, op in [("ADD (+)", "+"), ("SUBTRACT (-)", "-"), ("MULTIPLY (*)", "*"), ("DIVIDE (/)", "/")]:
    tk.Button(
        root,
        text=text,
        font=("Arial", 11),
        width=20,
        bg="#AF4C7D",
        fg="white",
        cursor="hand2",
        command=lambda o=op: calc(o),
    ).pack(pady=5)

root.mainloop()
