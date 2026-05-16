import tkinter as tk

def create_label():
    count = len(root.winfo_children())
    label = tk.Label(root, text=f"Label #{count}")
    label.pack(side="top")

root = tk.Tk()
root.geometry("500x500")
button = tk.Button(root, text="Create label", command=create_label)
button.pack(side="top")
root.mainloop()