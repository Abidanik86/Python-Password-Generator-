import tkinter as tk
import secrets
import string
from tkinter import font as tkfont

def generate_password(length: int) -> str:
    """Generate cryptographically secure password"""
    if length < 4:
        length = 4  # Minimum for all character types
    
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    # Guarantee at least one of each type using cryptographic randomness
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(special)
    ]
    
    # Fill remaining length with cryptographically random chars
    all_chars = lowercase + uppercase + digits + special
    password.extend(secrets.choice(all_chars) for _ in range(length - 4))
    
    # Cryptographically secure shuffle
    for i in range(len(password)):
        j = secrets.randbelow(len(password))
        password[i], password[j] = password[j], password[i]
    
    return "".join(password)

def calculate_strength(length: int) -> tuple:
    """Calculate password strength based on length"""
    if length < 8:
        return "Weak 😟", "#e74c3c"
    elif length < 12:
        return "Medium 😐", "#e67e22"
    elif length < 16:
        return "Strong 💪", "#27ae60"
    else:
        return "Very Strong 🔥", "#16a085"

def update_length_label(val):
    length = int(float(val))
    length_value_label.config(text=f"{length}")
    strength, color = calculate_strength(length)
    strength_label.config(text=f"Strength: {strength}", fg=color)

def on_generate():
    length = int(length_slider.get())
    
    # Button press effect
    generate_button.config(bg="#5a7a9b")
    root.update()
    root.after(100, lambda: generate_button.config(bg="#6c8ebf"))
    
    pw = generate_password(length)
    password_entry.config(state='normal')
    password_entry.delete(0, tk.END)
    password_entry.insert(0, pw)
    password_entry.icursor(tk.END)  # Move cursor to end so text is visible
    
    status_label.config(text="✨ Generated Successfully!", fg="#27ae60")
    
    # Glow effect animation
    password_entry.config(highlightbackground="#27ae60", highlightthickness=3)
    root.after(500, lambda: password_entry.config(highlightbackground="#d0d7de", highlightthickness=2))

def on_copy():
    pw = password_entry.get()
    if not pw:
        status_label.config(text="⚠️ Nothing to copy!", fg="#e67e22")
        return

    # Button press effect
    copy_button.config(bg="#5a9a8a")
    root.update()
    root.after(100, lambda: copy_button.config(bg="#6fb0a0"))
    
    root.clipboard_clear()
    root.clipboard_append(pw)
    status_label.config(text="📋 Copied to Clipboard!", fg="#27ae60")
    
    # Flash effect
    copy_button.config(text="✓ Copied!")
    root.after(1000, lambda: copy_button.config(text="📋 Copy"))

def on_enter_generate(e):
    generate_button.config(
        bg="#5a7a9b", 
        cursor="hand2",
        font=("Segoe UI", 12, "bold")
    )

def on_leave_generate(e):
    generate_button.config(
        bg="#6c8ebf",
        font=("Segoe UI", 11, "bold")
    )

def on_enter_copy(e):
    copy_button.config(
        bg="#5a9a8a", 
        cursor="hand2",
        font=("Segoe UI", 12, "bold")
    )

def on_leave_copy(e):
    copy_button.config(
        bg="#6fb0a0",
        font=("Segoe UI", 11, "bold")
    )

root = tk.Tk()
root.title("🔐 Password Generator")
root.geometry("560x550")
root.resizable(False, False)
root.config(bg="#e8ecef")

# Create a gradient effect frame with gentle colors
gradient_frame = tk.Frame(root, bg="#f5f7fa", highlightbackground="#d0d7de", highlightthickness=2)
gradient_frame.place(x=20, y=20, width=520, height=510)

# Title with cool styling
title_label = tk.Label(
    gradient_frame, 
    text="🔐 Password Generator", 
    font=("Segoe UI", 26, "bold"),
    bg="#f5f7fa",
    fg="#2c3e50"
)
title_label.pack(pady=25)


# Length slider section with modern styling
length_container = tk.Frame(gradient_frame, bg="#f5f7fa")
length_container.pack(pady=12, fill=tk.X, padx=40)

length_header = tk.Frame(length_container, bg="#f5f7fa")
length_header.pack(fill=tk.X)

length_label = tk.Label(
    length_header, 
    text="🔢 Password Length:", 
    font=("Segoe UI", 12, "bold"),
    bg="#f5f7fa",
    fg="#34495e"
)
length_label.pack(side=tk.LEFT)

length_value_label = tk.Label(
    length_header, 
    text="16", 
    font=("Segoe UI", 14, "bold"),
    bg="#f5f7fa",
    fg="#6c8ebf"
)
length_value_label.pack(side=tk.RIGHT)

# Slider for length with visible track
length_slider = tk.Scale(
    length_container,
    from_=4,
    to=32,
    orient=tk.HORIZONTAL,
    command=update_length_label,
    bg="#f5f7fa",
    fg="#2c3e50",
    highlightthickness=0,
    troughcolor="#d0d7de",
    activebackground="#6c8ebf",
    sliderrelief=tk.RAISED,
    length=400,
    width=20,
    font=("Segoe UI", 8),
    showvalue=0,
    cursor="hand2",
    borderwidth=1
)
length_slider.set(16)
length_slider.pack(pady=10, fill=tk.X)

# Strength indicator
strength_label = tk.Label(
    length_container,
    text="Strength: Strong 💪",
    font=("Segoe UI", 11, "bold"),
    bg="#f5f7fa",
    fg="#27ae60"
)
strength_label.pack(pady=(5, 0))

# Password display with modern styling - highly visible
password_label = tk.Label(
    gradient_frame,
    text="Generated Password:",
    font=("Segoe UI", 11, "bold"),
    bg="#f5f7fa",
    fg="#34495e"
)
password_label.pack(pady=(20, 5))

password_entry = tk.Entry(
    gradient_frame, 
    font=("Courier New", 16, "bold"), 
    width=32,
    bg="#ffffff",
    fg="#000000",
    insertbackground="#6c8ebf",
    relief=tk.SOLID,
    bd=3,
    justify="center",
    highlightthickness=2,
    borderwidth=2,
    highlightbackground="#d0d7de",
    highlightcolor="#6c8ebf",
    selectbackground="#6c8ebf",
    selectforeground="white",
    disabledbackground="#ffffff",
    disabledforeground="#000000"
)
password_entry.pack(pady=(5, 20), ipady=16)

# Cool button frame
btn_frame = tk.Frame(gradient_frame, bg="#f5f7fa")
btn_frame.pack(pady=10)

generate_button = tk.Button(
    btn_frame, 
    text="⚡ Generate", 
    command=on_generate, 
    width=14,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#6c8ebf",
    fg="white",
    activebackground="#5a7a9b",
    activeforeground="white",
    relief=tk.RAISED,
    bd=2,
    cursor="hand2"
)
generate_button.pack(side=tk.LEFT, padx=8)
generate_button.bind("<Enter>", on_enter_generate)
generate_button.bind("<Leave>", on_leave_generate)

copy_button = tk.Button(
    btn_frame, 
    text="📋 Copy", 
    command=on_copy, 
    width=14,
    height=2,
    font=("Segoe UI", 11, "bold"),
    bg="#6fb0a0",
    fg="white",
    activebackground="#5a9a8a",
    activeforeground="white",
    relief=tk.RAISED,
    bd=2,
    cursor="hand2"
)
copy_button.pack(side=tk.LEFT, padx=8)
copy_button.bind("<Enter>", on_enter_copy)
copy_button.bind("<Leave>", on_leave_copy)

# Status label with cool styling
status_label = tk.Label(
    gradient_frame, 
    text="🚀 Ready to generate your secure password!", 
    font=("Segoe UI", 11),
    bg="#f5f7fa",
    fg="#5d6d7e",
    height=2
)
status_label.pack(pady=15)

root.mainloop()