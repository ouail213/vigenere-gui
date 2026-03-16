import tkinter as tk
from tkinter import messagebox

# ===============================
# Vigenere Cipher Functions
# ===============================

ALPHABET = [chr(i) for i in range(65, 91)]  # A-Z
ALPHABET += [chr(i) for i in range(97, 123)]  # a-z

ASCII_RANGE = [chr(i) for i in range(32, 127)]  # 32-126 for advanced mode

def vigenere_encrypt_basic(plaintext, key):
    ciphertext = ""
    key_len = len(key)
    key_index = 0

    for char in plaintext:
        if char in ALPHABET:
            shift = ALPHABET.index(key[key_index % key_len])
            idx = (ALPHABET.index(char) + shift) % len(ALPHABET)
            ciphertext += ALPHABET[idx]
            key_index += 1
        else:
            ciphertext += char
    return ciphertext

def vigenere_decrypt_basic(ciphertext, key):
    plaintext = ""
    key_len = len(key)
    key_index = 0

    for char in ciphertext:
        if char in ALPHABET:
            shift = ALPHABET.index(key[key_index % key_len])
            idx = (ALPHABET.index(char) - shift) % len(ALPHABET)
            plaintext += ALPHABET[idx]
            key_index += 1
        else:
            plaintext += char
    return plaintext

def vigenere_encrypt_advanced(plaintext, key):
    ciphertext = ""
    key_len = len(key)
    key_index = 0

    for char in plaintext:
        if char in ASCII_RANGE:
            shift = ASCII_RANGE.index(key[key_index % key_len])
            idx = (ASCII_RANGE.index(char) + shift) % len(ASCII_RANGE)
            ciphertext += ASCII_RANGE[idx]
            key_index += 1
        else:
            ciphertext += char
    return ciphertext

def vigenere_decrypt_advanced(ciphertext, key):
    plaintext = ""
    key_len = len(key)
    key_index = 0

    for char in ciphertext:
        if char in ASCII_RANGE:
            shift = ASCII_RANGE.index(key[key_index % key_len])
            idx = (ASCII_RANGE.index(char) - shift) % len(ASCII_RANGE)
            plaintext += ASCII_RANGE[idx]
            key_index += 1
        else:
            plaintext += char
    return plaintext

# ===============================
# GUI Functions
# ===============================

def encrypt():
    text = input_text.get("1.0", tk.END).strip()
    key = key_entry.get()

    if not text or not key:
        messagebox.showerror("Error", "Please enter text and key")
        return

    mode = mode_var.get()
    if mode == "Basic":
        result = vigenere_encrypt_basic(text, key)
    else:
        result = vigenere_encrypt_advanced(text, key)

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)

def decrypt():
    text = input_text.get("1.0", tk.END).strip()
    key = key_entry.get()

    if not text or not key:
        messagebox.showerror("Error", "Please enter text and key")
        return

    mode = mode_var.get()
    if mode == "Basic":
        result = vigenere_decrypt_basic(text, key)
    else:
        result = vigenere_decrypt_advanced(text, key)

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)

# ===============================
# GUI Layout
# ===============================

root = tk.Tk()
root.title("Vigenère Cipher GUI")
root.geometry("600x450")

tk.Label(root, text="Input Text").pack()
input_text = tk.Text(root, height=5, width=70)
input_text.pack()

tk.Label(root, text="Encryption Key").pack()
key_entry = tk.Entry(root, width=40)
key_entry.pack()

tk.Label(root, text="Mode").pack()
mode_var = tk.StringVar(value="Basic")
mode_menu = tk.OptionMenu(root, mode_var, "Basic", "Advanced")
mode_menu.pack()

button_frame = tk.Frame(root)
button_frame.pack(pady=10)
tk.Button(button_frame, text="Encrypt", command=encrypt).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Decrypt", command=decrypt).grid(row=0, column=1, padx=5)

tk.Label(root, text="Result").pack()
output_text = tk.Text(root, height=5, width=70)
output_text.pack()

root.mainloop()