import tkinter as tk
import string

def check_password():
    password = entry.get()

    upper_case = any(c in string.ascii_uppercase for c in password)
    lower_case = any(c in string.ascii_lowercase for c in password)
    special = any(c in string.punctuation for c in password)
    digits = any(c in string.digits for c in password)

    characters = sum([upper_case, lower_case, special, digits])

    length = len(password)
    score = 0

    if length > 8:
        score += 1
    if length > 12:
        score += 1
    if length > 16:
        score += 1
    if length > 20:
        score += 1

    if characters > 1:
        score += 1
    if characters > 2:
        score += 1
    if characters > 3:
        score += 1

    if score < 4:
        strength = "Weak"
        color = "red"
    elif score == 4:
        strength = "Moderate"
        color = "orange"
    else:
        strength = "Strong"
        color = "green"

    result.config(
        text=f"{strength}\nScore: {score}/7",
        fg=color
    )

window = tk.Tk()

window.title("Password Strength Checker")
window.geometry("450x350")

title = tk.Label(
    window,
    text="Password Strength Checker",
    font=("Arial", 18)
)
title.pack(pady=20)

entry = tk.Entry(window, font=("Arial", 16), show="*")
entry.pack(pady=10)

button = tk.Button(
    window,
    text="Check Password",
    command=check_password
)
button.pack(pady=15)

result = tk.Label(window, text="", font=("Arial", 18))
result.pack(pady=20)

window.mainloop()