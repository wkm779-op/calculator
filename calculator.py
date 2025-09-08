import tkinter as tk
from tkinter import messagebox
import math

# Main Application
class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("400x550")
        self.root.resizable(False, False)

        # History
        self.history = []

        # Header
        header = tk.Label(root, text="Product developed by: Aamir Jamil",
                          font=("Arial", 10, "bold"), fg="white", bg="black", pady=5)
        header.pack(fill="x")

        # Entry widget for input/output
        self.entry = tk.Entry(root, font=("Arial", 18), borderwidth=5, relief="ridge", justify="right")
        self.entry.pack(fill="x", padx=10, pady=10, ipady=8)

        # Buttons
        self.create_buttons()

        # History Button
        history_btn = tk.Button(root, text="History", font=("Arial", 12, "bold"),
                                bg="orange", fg="black", command=self.show_history)
        history_btn.pack(side="bottom", fill="x")

    def create_buttons(self):
        btn_frame = tk.Frame(self.root)
        btn_frame.pack()

        # Button layout
        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("%", 4, 2), ("+", 4, 3),
            ("π", 5, 0), ("C", 5, 1), ("=", 5, 2, 2)
        ]

        for (text, row, col, colspan) in [(b[0], b[1], b[2], b[3] if len(b) == 4 else 1) for b in buttons]:
            btn = tk.Button(btn_frame, text=text, font=("Arial", 14), width=5, height=2,
                            command=lambda t=text: self.on_click(t))
            btn.grid(row=row, column=col, columnspan=colspan, padx=5, pady=5, sticky="nsew")

    def on_click(self, char):
        if char == "C":
            self.entry.delete(0, tk.END)
        elif char == "=":
            try:
                expr = self.entry.get().replace("π", str(math.pi))
                result = eval(expr)
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
                # Save history
                self.history.append(f"{expr} = {result}")
            except Exception:
                messagebox.showerror("Error", "Invalid Input")
        else:
            self.entry.insert(tk.END, char)

    def show_history(self):
        if not self.history:
            messagebox.showinfo("History", "No calculations yet!")
        else:
            history_text = "\n".join(self.history[-10:])  # show last 10
            messagebox.showinfo("Calculation History", history_text)


if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()
