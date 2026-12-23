
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from text_cleaner import clean_text


# Function to clean the user's text
def clean_input():
    original_text = input_area.get("1.0", tk.END).strip()

    if not original_text:
        messagebox.showwarning(
            "Empty Input",
            "Please enter some text to clean."
        )
        return

    result = clean_text(original_text)

    output_area.config(state="normal")
    output_area.delete("1.0", tk.END)
    output_area.insert(tk.END, result)
    output_area.config(state="disabled")


# Function to clear both text areas
def clear_text():
    input_area.delete("1.0", tk.END)

    output_area.config(state="normal")
    output_area.delete("1.0", tk.END)
    output_area.config(state="disabled")


# Function to copy cleaned text
def copy_text():
    result = output_area.get("1.0", tk.END).strip()

    if not result:
        messagebox.showwarning(
            "No Text",
            "There is no cleaned text to copy."
        )
        return

    window.clipboard_clear()
    window.clipboard_append(result)

    messagebox.showinfo(
        "Copied",
        "Cleaned text copied successfully!"
    )


# Create the main window
window = tk.Tk()
window.title("AI Generated Text Cleaner")
window.geometry("900x700")
window.configure(bg="#f0f2f5")

# Main heading
heading = tk.Label(
    window,
    text="AI GENERATED TEXT CLEANER",
    font=("Arial", 22, "bold"),
    bg="#f0f2f5",
    fg="#1a237e"
)
heading.pack(pady=15)

# Description
description = tk.Label(
    window,
    text="Remove unwanted symbols, emojis and AI formatting.",
    font=("Arial", 11),
    bg="#f0f2f5",
    fg="#555555"
)
description.pack(pady=5)

# Input heading
input_label = tk.Label(
    window,
    text="Enter Your Text:",
    font=("Arial", 12, "bold"),
    bg="#f0f2f5"
)
input_label.pack(anchor="w", padx=30, pady=(15, 5))

# Input text area
input_area = scrolledtext.ScrolledText(
    window,
    height=10,
    font=("Arial", 11),
    wrap=tk.WORD
)
input_area.pack(fill=tk.BOTH, padx=30, pady=5, expand=True)

# Clean button
clean_button = ttk.Button(
    window,
    text="Clean Text",
    command=clean_input
)
clean_button.pack(pady=12)

# Output heading
output_label = tk.Label(
    window,
    text="Cleaned Text:",
    font=("Arial", 12, "bold"),
    bg="#f0f2f5"
)
output_label.pack(anchor="w", padx=30, pady=5)

# Output text area
output_area = scrolledtext.ScrolledText(
    window,
    height=10,
    font=("Arial", 11),
    wrap=tk.WORD,
    state="disabled"
)
output_area.pack(fill=tk.BOTH, padx=30, pady=5, expand=True)

# Buttons frame
button_frame = tk.Frame(window, bg="#f0f2f5")
button_frame.pack(pady=15)

clear_button = ttk.Button(
    button_frame,
    text="Clear",
    command=clear_text
)
clear_button.pack(side=tk.LEFT, padx=10)

copy_button = ttk.Button(
    button_frame,
    text="Copy Cleaned Text",
    command=copy_text
)
copy_button.pack(side=tk.LEFT, padx=10)

# Start the application
window.mainloop()
