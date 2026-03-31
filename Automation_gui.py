import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

def move_files():
    source = filedialog.askdirectory(title="Select Source Folder")
    dest = filedialog.askdirectory(title="Select Destination Folder")

    if not source or not dest:
        messagebox.showerror("Error", "Select both folders!")
        return

    count = 0

    for file in os.listdir(source):
        if file.endswith(".jpg"):
            shutil.move(os.path.join(source, file),
                        os.path.join(dest, file))
            count += 1

    messagebox.showinfo("Done", f"{count} files moved!")

root = tk.Tk()
root.title("File Mover")

tk.Button(root, text="Move JPG Files", command=move_files).pack(pady=20)

root.mainloop()