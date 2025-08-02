import tkinter as tk
import random

# Main application window
root = tk.Tk()
root.title("Snake Water Gun Game")
root.geometry("400x400")
root.resizable(False, False)

# Global variables
choices = ["Snake", "Water", "Gun"]

# Game Logic
def play(user_choice):
    comp_choice = random.choice(choices)
    result = ""

    if user_choice == comp_choice:
        result = "It's a Draw!"
    elif user_choice == "Snake":
        result = "You Win!" if comp_choice == "Water" else "You Lose!"
    elif user_choice == "Water":
        result = "You Win!" if comp_choice == "Gun" else "You Lose!"
    elif user_choice == "Gun":
        result = "You Win!" if comp_choice == "Snake" else "You Lose!"

    result_text.set(f"Your Choice: {user_choice}\nComputer's Choice: {comp_choice}\n\nResult: {result}")

# UI Elements
label = tk.Label(root, text="Choose Snake, Water, or Gun", font=("Arial", 16))
label.pack(pady=20)

result_text = tk.StringVar()
result_label = tk.Label(root, textvariable=result_text, font=("Arial", 12), justify="center")
result_label.pack(pady=20)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

snake_btn = tk.Button(button_frame, text="Snake", width=10, command=lambda: play("Snake"))
snake_btn.grid(row=0, column=0, padx=5)

water_btn = tk.Button(button_frame, text="Water", width=10, command=lambda: play("Water"))
water_btn.grid(row=0, column=1, padx=5)

gun_btn = tk.Button(button_frame, text="Gun", width=10, command=lambda: play("Gun"))
gun_btn.grid(row=0, column=2, padx=5)

# Start the GUI loop
root.mainloop()
