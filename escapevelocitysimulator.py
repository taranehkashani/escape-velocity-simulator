import tkinter as tk
from tkinter import ttk
import math
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

G = 6.674e-11  # gravitational constant

def calculate_escape_velocity(mass, radius):
    return math.sqrt(2 * G * mass / radius)
def check_escape():
    try:
        mass = float(mass_var.get())
        radius = float(radius_var.get())
        velocity = float(velocity_var.get())
    except ValueError:
        result_label.config(text="Enter valid numbers!", foreground="red")
        return

    v_escape = calculate_escape_velocity(mass, radius)
    result_label.config(text=f"Escape velocity: {v_escape:.2f} m/s", foreground="black")

    if velocity >= v_escape:
        status_label.config(text="Spacecraft will escape!", foreground="green")
    else:
        status_label.config(text="Spacecraft will NOT escape.", foreground="red")

    # plot comparison
    ax.clear()
    ax.bar(["Escape velocity", "Spacecraft velocity"], [v_escape, velocity], color=['orange','blue'])
    ax.set_ylabel("Velocity (m/s)")
    ax.set_title("Escape Velocity Check")
    canvas.draw()

# GUI setup
root = tk.Tk()
root.title("Escape Velocity Simulator")

frame = ttk.Frame(root)
frame.pack(padx=10, pady=10)

ttk.Label(frame, text="Planet mass (kg):").grid(row=0, column=0, sticky="w")
mass_var = tk.StringVar(value="5.972e24")  # default: Earth mass
ttk.Entry(frame, textvariable=mass_var).grid(row=0, column=1)

ttk.Label(frame, text="Planet radius (m):").grid(row=1, column=0, sticky="w")
radius_var = tk.StringVar(value="6371000")  # default: Earth radius
ttk.Entry(frame, textvariable=radius_var).grid(row=1, column=1)

ttk.Label(frame, text="Spacecraft velocity (m/s):").grid(row=2, column=0, sticky="w")
velocity_var = tk.StringVar(value="11000")
ttk.Entry(frame, textvariable=velocity_var).grid(row=2, column=1)

ttk.Button(frame, text="Check Escape", command=check_escape).grid(row=3, column=0, columnspan=2, pady=5)

result_label = ttk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=5)

status_label = ttk.Label(root, text="", font=("Arial", 14, "bold"))
status_label.pack(pady=5)

# Matplotlib plot
fig = plt.Figure(figsize=(5,3))
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack()

root.mainloop()
