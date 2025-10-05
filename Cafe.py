import tkinter as tk

# Prices
menu = {
    "Coffee": 50,
    "Tea": 30,
    "Sandwich": 80,
    "Cake": 100
}

# Main window
root = tk.Tk()
root.title("Cafe App")
root.geometry("300x400")
root.config(bg="beige")

# Heading
tk.Label(root, text="Welcome to Ismail's Cafe", font=("Arial", 16), bg="beige").pack(pady=10)

# Variables for checkboxes
vars = {item: tk.IntVar() for item in menu}

# Create checkboxes
for item, price in menu.items():
    tk.Checkbutton(root, text=f"{item} - ₹{price}", variable=vars[item], bg="beige").pack(anchor="w", padx=20)

# Calculate total
def calculate_total():
    total = sum(menu[item] for item in menu if vars[item].get())
    result_label.config(text=f"Total: ₹{total}")

# Button
tk.Button(root, text="Calculate Bill", command=calculate_total).pack(pady=20)

# Result
result_label = tk.Label(root, text="", font=("Arial", 14), bg="beige")
result_label.pack()

# Run app
root.mainloop()
