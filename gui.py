# AI Acknowledgement:
# ChatGPT was used to explain Python concepts,
# provide feedback and review my code.

import tkinter as tk
MIDNIGHT = "#101C30"
GOLD = "#D4AF67"
WHITE = "#FFFFFF"
SOFT_GREY = "#F2F4F7"
window = tk.Tk()
window.title("Bansab Ventures - Inventory Management System")
window.geometry("1000x650")
window.configure(bg=MIDNIGHT)
heading = tk.Label(
    window,
    text="BANSAB VENTURES",
    font=("Segoe UI", 32, "bold"),
    bg=MIDNIGHT,
    fg=GOLD
)
heading.pack(pady=(80, 10))
subtitle = tk.Label(
    window,
    text="INVENTORY MANAGEMENT SYSTEM",
    font=("Segoe UI", 14),
    bg=MIDNIGHT,
    fg=WHITE
)
subtitle.pack(pady=5)
welcome = tk.Label(
    window,
    text="Welcome to Bansab",
    font=("Segoe UI", 26, "bold"),
    bg=MIDNIGHT,
    fg=WHITE
)
welcome.pack(pady=(50, 10))
slogan = tk.Label(
    window,
    text="Manage smarter. Grow stronger.",
    font=("Segoe UI", 14),
    bg=MIDNIGHT,
    fg=WHITE
)
slogan.pack(pady=5)
start_button = tk.Button(
    window,
    text="Get Started",
    font=("Segoe UI", 14, "bold"),
    bg=GOLD,
    fg=MIDNIGHT,
    width=20,
    cursor="hand2",
    relief="flat"
)
start_button.pack(pady=40)
description = tk.Label(
    window,
    text="Secure inventory and sales management",
    font=("Segoe UI", 11),
    bg=MIDNIGHT,
    fg=SOFT_GREY
)
description.pack()
footer = tk.Label(
    window,
    text="© 2026 Bansab Ventures",
    font=("Segoe UI", 10),
    bg=MIDNIGHT,
    fg=GOLD
)
footer.pack(side="bottom", pady=20)
window.mainloop()

