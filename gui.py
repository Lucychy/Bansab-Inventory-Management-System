# AI Acknowledgement:
# ChatGPT was used to explain Python concepts,
# provide feedback and review my code.

import tkinter as tk
MIDNIGHT = "#101C30"
GOLD = "#D4AF67"
WHITE = "#FFFFFF"
SOFT_GREY = "#F2F4F7"
def rounded_rectangle(canvas, x1, y1, x2, y2, radius, **kwargs):
    points = [
        x1 + radius, y1,
        x2 - radius, y1,
        x2, y1,
        x2, y1 + radius,
        x2, y2 - radius,
        x2, y2,
        x2 - radius, y2,
        x1 + radius, y2,
        x1, y2,
        x1, y2 - radius,
        x1, y1 + radius,
        x1, y1
    ]
    return canvas.create_polygon(
    points,
    smooth=True,
    splinesteps=100,
    **kwargs
)
window = tk.Tk()
window.title("Bansab Ventures - Inventory Management System")
window.geometry("1000x650")
window.configure(bg=MIDNIGHT)
header_frame = tk.Frame(window, bg=MIDNIGHT)
header_frame.pack(fill="x", padx=40, pady=(25, 15))
header_icon = tk.Label(
    header_frame,
    text="▣",
    font=("Segoe UI Symbol", 28),
    bg=MIDNIGHT,
    fg=GOLD
)
header_icon.pack(side="left", padx=(0, 12))
heading = tk.Label(
    header_frame,
    text="BANSAB INVENTORY",
    font=("Segoe UI", 22, "bold"),
    bg=MIDNIGHT,
    fg=GOLD
)
heading.pack(side="left")
divider = tk.Frame(window, bg=GOLD, height=2)
divider.pack(fill="x", padx=40)
content_frame = tk.Frame(window, bg=MIDNIGHT)
content_frame.pack(fill="both", expand=True, padx=40, pady=10)
left_frame = tk.Frame(content_frame, bg=MIDNIGHT)
left_frame.pack(side="left", fill="both", expand=True)

right_frame = tk.Frame(content_frame, bg=MIDNIGHT)
right_frame.pack(side="right", fill="both", expand=True)
phone_canvas = tk.Canvas(
    right_frame,
    width=420,
    height=340,
    bg=MIDNIGHT,
    highlightthickness=0
)
phone_canvas.pack(anchor="w", pady=10)
phone_canvas.create_oval(
    65, 25, 355, 315,
    fill="#182A42",
    outline="#263B51",
    width=2
)

phone_canvas.create_oval(
    85, 45, 335, 295,
    outline=GOLD,
    width=1
)
existing_shapes = phone_canvas.find_all()

rounded_rectangle(
    phone_canvas,
    95, 55, 225, 285,
    radius=45,
    fill="#26364B",
    outline=GOLD,
    width=3
)
phone_canvas.create_oval(
    108, 68, 140, 100,
    fill="#080F1C",
    outline=GOLD,
    width=2
)

phone_canvas.create_oval(
    150, 88, 182, 120,
    fill="#080F1C",
    outline=GOLD,
    width=2
)

phone_canvas.create_oval(
    108, 108, 140, 140,
    fill="#080F1C",
    outline=GOLD,
    width=2
)
rounded_rectangle(
    phone_canvas,
    200, 75, 330, 305,
    radius=45,
    fill="#080F1C",
    outline=GOLD,
    width=3
)
rounded_rectangle(
    phone_canvas,
    207, 82, 323, 298,
    radius=38,
    fill="#132137",
    outline="#263B51",
    width=1
)
phone_canvas.create_text(
    265, 175,
    text="B",
    font=("Georgia", 48, "bold"),
    fill=GOLD
)

phone_canvas.create_text(
    265, 220,
    text="BANSAB",
    font=("Segoe UI", 10, "bold"),
    fill=GOLD
)
phone_canvas.create_oval(
    259, 90, 271, 102,
    fill="#080F1C",
    outline=GOLD
)

phone_canvas.create_line(
    245, 287, 285, 287,
    fill=GOLD,
    width=3
)
for shape in phone_canvas.find_all():
    if shape not in existing_shapes:
        phone_canvas.scale(shape, 210, 170, 0.85, 0.90)
subtitle = tk.Label(
    left_frame,
    text="SMART BUSINESS MANAGEMENT",
    font=("Segoe UI", 11, "bold"),
    bg=MIDNIGHT,
    fg=GOLD
)
subtitle.pack(anchor="w", pady=(15, 10))
welcome = tk.Label(
    left_frame,
    text="Welcome to\nBansab Ventures",
    font=("Segoe UI", 30, "bold"),
    bg=MIDNIGHT,
    fg=WHITE,
    justify="left"
)
welcome.pack(anchor="w", pady=10)
slogan = tk.Label(
    left_frame,
    text="Manage smarter. Grow stronger.",
    font=("Segoe UI", 14, "bold"),
    bg=MIDNIGHT,
    fg=GOLD
)
slogan.pack(anchor="w", pady=(5, 15))
description = tk.Label(
    left_frame,
    text="Manage your inventory, track sales and grow your business — all in one place.",
    font=("Segoe UI", 12),
    bg=MIDNIGHT,
    fg=SOFT_GREY,
    wraplength=380,
    justify="left"
)
description.pack(anchor="w", pady=(0, 20))
start_button = tk.Button(
    left_frame,
    text="Get Started  →",
    font=("Segoe UI", 14, "bold"),
    bg=GOLD,
    fg=MIDNIGHT,
    width=16,
    cursor="hand2",
    relief="flat"
)
start_button.pack(anchor="w", pady=(5, 10), ipady=8)
features_frame = tk.Frame(window, bg=MIDNIGHT)
features_frame.pack(fill="x", padx=40, pady=(0, 10))
inventory_card = tk.Frame(
    features_frame,
    bg="#1B2D45"
)
inventory_card.pack(
    side="left",
    fill="both",
    expand=True,
    padx=5
)
inventory_icon = tk.Label(
    inventory_card,
    text="▣",
    font=("Segoe UI Symbol", 24),
    bg="#1B2D45",
    fg=GOLD
)
inventory_icon.pack(pady=(8, 0))
inventory_title = tk.Label(
    inventory_card,
    text="Smart Inventory",
    font=("Segoe UI", 13, "bold"),
    bg="#1B2D45",
    fg=GOLD
)
inventory_title.pack(pady=(0, 5))

inventory_description = tk.Label(
    inventory_card,
    text="Manage and monitor your phone stock.",
    font=("Segoe UI", 10),
    bg="#1B2D45",
    fg=SOFT_GREY,
    wraplength=240
)
inventory_description.pack(pady=(0, 12))
sales_card = tk.Frame(
    features_frame,
    bg="#1B2D45"
)
sales_card.pack(
    side="left",
    fill="both",
    expand=True,
    padx=5
)
sales_icon = tk.Label(
    sales_card,
    text="↗",
    font=("Segoe UI Symbol", 24),
    bg="#1B2D45",
    fg=GOLD
)
sales_icon.pack(pady=(8, 0))
sales_title = tk.Label(
    sales_card,
    text="Sales Tracking",
    font=("Segoe UI", 13, "bold"),
    bg="#1B2D45",
    fg=GOLD
)
sales_title.pack(pady=(0, 5))
sales_description = tk.Label(
    sales_card,
    text="Track sales and business performance.",
    font=("Segoe UI", 10),
    bg="#1B2D45",
    fg=SOFT_GREY,
    wraplength=240
)
sales_description.pack(pady=(0, 12))
security_card = tk.Frame(
    features_frame,
    bg="#1B2D45"
)
security_card.pack(
    side="left",
    fill="both",
    expand=True,
    padx=5
)
security_icon = tk.Label(
    security_card,
    text="◆",
    font=("Segoe UI Symbol", 24),
    bg="#1B2D45",
    fg=GOLD
)
security_icon.pack(pady=(8, 0))
security_title = tk.Label(
    security_card,
    text="Secure Access",
    font=("Segoe UI", 13, "bold"),
    bg="#1B2D45",
    fg=GOLD
)
security_title.pack(pady=(0, 5))
security_description = tk.Label(
    security_card,
    text="Protected role-based access.",
    font=("Segoe UI", 10),
    bg="#1B2D45",
    fg=SOFT_GREY,
    wraplength=240
)
security_description.pack(pady=(0, 12))
footer = tk.Label(
    window,
    text="© 2026 Bansab Ventures | All rights reserved",
    font=("Segoe UI", 10),
    bg=MIDNIGHT,
    fg="#94A3B8"
)
footer.pack(side="bottom", pady=15)
window.mainloop()

