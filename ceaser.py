import tkinter as tk
from tkinter import messagebox

# Functions
def encrypt(text, key):
    result = ""
    for char in text:
        if char.isalpha():
            shift = key % 26
            if char.isupper():
                result += chr((ord(char) - 65 + shift) % 26 + 65)
            else:
                result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result

def decrypt(text, key):
    return encrypt(text, -key)

def process():
    text = text_entry.get()
    key_raw = key_entry.get().strip()
    try:
        key = int(key_raw)
    except ValueError:
        messagebox.showerror("Error", "Key must be an integer (e.g. -3, 5).")
        return

    if action.get() == "Encrypt":
        result = encrypt(text, key)
    else:
        result = decrypt(text, key)

    result_label.config(text=f"Result: {result}")

# GUI setup
root = tk.Tk()
root.title("Simple Caesar Cipher")

tk.Label(root, text="Enter your message:").pack(pady=5)
text_entry = tk.Entry(root, width=50)
text_entry.pack(pady=5)

tk.Label(root, text="Enter key number:").pack(pady=5)
key_entry = tk.Entry(root, width=10)
key_entry.pack(pady=5)

action = tk.StringVar(value="Encrypt")
tk.Radiobutton(root, text="Encrypt", variable=action, value="Encrypt").pack()
tk.Radiobutton(root, text="Decrypt", variable=action, value="Decrypt").pack()

tk.Button(root, text="Submit", command=process).pack(pady=10)

result_label = tk.Label(root, text="Result: ")
result_label.pack(pady=10)

root.mainloop()
