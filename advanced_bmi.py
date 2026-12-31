
# ==================================================
# PROJECT: ADVANCED BMI CALCULATOR
# LANGUAGE: PYTHON
# GUI: TKINTER
# DATABASE: SQLITE3
# GRAPH: MATPLOTLIB
# ==================================================

import tkinter as tk
from tkinter import messagebox
import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt


# DATABASE CONNECTION
DB_NAME = "bmi_database.db"


def connect_database():

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bmi_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            weight REAL NOT NULL,
            height REAL NOT NULL,
            bmi REAL NOT NULL,
            category TEXT NOT NULL,
            record_date TEXT NOT NULL
        )
    """)

    connection.commit()

    return connection


# BMI CALCULATION
def calculate_bmi(weight, height):

    return weight / (height * height)


# ADULT BMI CATEGORY
def get_category(bmi):

    if bmi < 18.5:
        return "Underweight"

    elif bmi < 25:
        return "Normal"

    elif bmi < 30:
        return "Overweight"

    else:
        return "Obese"


# SAVE RECORD
def save_record(name, age, weight, height, bmi, category):

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO bmi_records
        (name, age, weight, height, bmi, category, record_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        name,
        age,
        weight,
        height,
        bmi,
        category,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


# CALCULATE BUTTON FUNCTION
def calculate():

    try:

        name = name_entry.get().strip()

        age = int(age_entry.get())

        weight = float(weight_entry.get())

        height = float(height_entry.get())

        # INPUT VALIDATION

        if not name:
            messagebox.showerror(
                "Error", "Please enter user name."
            )
            return

        if age <= 0:
            messagebox.showerror(
                "Error", "Age must be positive."
            )
            return

        if weight <= 0 or height <= 0:
            messagebox.showerror(
                "Error", "Weight and height must be positive."
            )
            return

        # BMI CALCULATION

        bmi = calculate_bmi(weight, height)

        result_label.config(
            text=f"BMI Value: {bmi:.2f}",
            fg="blue"
        )

        # AGE-SPECIFIC SAFETY

        if age < 20:

            category_label.config(
                text="Adult category: Not applicable",
                fg="orange"
            )

            messagebox.showinfo(
                "Information",
                "For people below 20 years, "
                "age-specific BMI assessment is needed. "
                "No adult category or history will be saved."
            )

            return

        # ADULT CATEGORY

        category = get_category(bmi)

        if category == "Normal":
            color = "green"

        elif category == "Underweight":
            color = "orange"

        else:
            color = "red"

        category_label.config(
            text=f"Category: {category}",
            fg=color
        )

        # SAVE DATA IN DATABASE

        save_record(
            name, age, weight, height, bmi, category
        )

        messagebox.showinfo(
            "Success",
            "BMI record saved successfully!"
        )

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numeric values."
        )

    except sqlite3.Error as error:

        messagebox.showerror(
            "Database Error",
            f"Database problem: {error}"
        )

    except Exception as error:

        messagebox.showerror(
            "Error",
            f"Something went wrong: {error}"
        )


# VIEW HISTORY
def view_history():

    name = name_entry.get().strip()

    if not name:
        messagebox.showerror(
            "Error", "Please enter user name."
        )
        return

    try:

        connection = connect_database()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT bmi, category, record_date
            FROM bmi_records
            WHERE LOWER(name) = LOWER(?)
            ORDER BY record_date DESC
        """, (name,))

        records = cursor.fetchall()

        connection.close()

        if not records:

            messagebox.showinfo(
                "History", "No records found."
            )
            return

        history_window = tk.Toplevel(root)

        history_window.title("BMI History")
        history_window.geometry("550x350")

        history_title = tk.Label(
            history_window,
            text=f"History of {name}",
            font=("Arial", 16, "bold")
        )

        history_title.pack(pady=10)

        history_text = tk.Text(
            history_window,
            width=65,
            height=15
        )

        history_text.pack(padx=10, pady=10)

        for bmi, category, date in records:

            history_text.insert(
                tk.END,
                f"Date: {date}\n"
                f"BMI: {bmi:.2f}\n"
                f"Category: {category}\n"
                f"-----------------------------\n"
            )

        history_text.config(state="disabled")

    except sqlite3.Error as error:

        messagebox.showerror(
            "Database Error", str(error)
        )


# DISPLAY GRAPH
def show_graph():

    name = name_entry.get().strip()

    if not name:
        messagebox.showerror(
            "Error", "Please enter user name."
        )
        return

    try:

        connection = connect_database()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT bmi, record_date
            FROM bmi_records
            WHERE LOWER(name) = LOWER(?)
            ORDER BY record_date ASC
        """, (name,))

        records = cursor.fetchall()

        connection.close()

        if len(records) < 2:

            messagebox.showinfo(
                "Graph",
                "At least two saved records are required."
            )
            return

        bmi_values = [record[0] for record in records]

        dates = [
            record[1].split(" ")[0]
            for record in records
        ]

        plt.figure(figsize=(9, 5))

        plt.plot(
            dates,
            bmi_values,
            marker="o",
            linestyle="-",
            label="BMI"
        )

        plt.title(f"BMI Record Chart - {name}")

        plt.xlabel("Date")

        plt.ylabel("BMI Value")

        plt.xticks(rotation=45)

        plt.grid(True)

        plt.legend()

        plt.tight_layout()

        plt.show()

    except sqlite3.Error as error:

        messagebox.showerror(
            "Database Error", str(error)
        )

    except Exception as error:

        messagebox.showerror(
            "Graph Error", str(error)
        )


# CLEAR INPUT FIELDS
def clear_fields():

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)

    result_label.config(text="")
    category_label.config(text="")


# MAIN GUI WINDOW
root = tk.Tk()

root.title("Advanced BMI Calculator")

root.geometry("550x600")

root.resizable(False, False)

root.configure(bg="#EAF2F8")


# APPLICATION TITLE
title_label = tk.Label(
    root,
    text="BMI CALCULATOR",
    font=("Arial", 22, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)

title_label.pack(pady=20)


# INPUT FRAME
input_frame = tk.Frame(
    root,
    bg="white",
    padx=25,
    pady=20
)

input_frame.pack(padx=25, pady=10, fill="x")


# USER NAME
tk.Label(
    input_frame,
    text="User Name:",
    font=("Arial", 12),
    bg="white"
).grid(row=0, column=0, pady=10, sticky="w")

name_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    width=25
)

name_entry.grid(row=0, column=1, pady=10)


# AGE
tk.Label(
    input_frame,
    text="Age:",
    font=("Arial", 12),
    bg="white"
).grid(row=1, column=0, pady=10, sticky="w")

age_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    width=25
)

age_entry.grid(row=1, column=1, pady=10)


# WEIGHT
tk.Label(
    input_frame,
    text="Weight (kg):",
    font=("Arial", 12),
    bg="white"
).grid(row=2, column=0, pady=10, sticky="w")

weight_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    width=25
)

weight_entry.grid(row=2, column=1, pady=10)


# HEIGHT
tk.Label(
    input_frame,
    text="Height (m):",
    font=("Arial", 12),
    bg="white"
).grid(row=3, column=0, pady=10, sticky="w")

height_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    width=25
)

height_entry.grid(row=3, column=1, pady=10)


# BUTTON FRAME
button_frame = tk.Frame(
    root,
    bg="#EAF2F8"
)

button_frame.pack(pady=15)


# CALCULATE BUTTON
tk.Button(
    button_frame,
    text="Calculate BMI",
    command=calculate,
    bg="#2874A6",
    fg="white",
    font=("Arial", 11, "bold"),
    width=16
).grid(row=0, column=0, padx=5, pady=5)


# HISTORY BUTTON
tk.Button(
    button_frame,
    text="View History",
    command=view_history,
    bg="#239B56",
    fg="white",
    font=("Arial", 11, "bold"),
    width=16
).grid(row=0, column=1, padx=5, pady=5)


# GRAPH BUTTON
tk.Button(
    button_frame,
    text="Show Graph",
    command=show_graph,
    bg="#884EA0",
    fg="white",
    font=("Arial", 11, "bold"),
    width=16
).grid(row=1, column=0, padx=5, pady=5)


# CLEAR BUTTON
tk.Button(
    button_frame,
    text="Clear",
    command=clear_fields,
    bg="#CA6F1E",
    fg="white",
    font=("Arial", 11, "bold"),
    width=16
).grid(row=1, column=1, padx=5, pady=5)


# RESULT LABEL
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 16, "bold"),
    bg="#EAF2F8"
)

result_label.pack(pady=10)


# CATEGORY LABEL
category_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold"),
    bg="#EAF2F8"
)

category_label.pack(pady=5)


# FOOTER
footer_label = tk.Label(
    root,
    text="Python | Tkinter | SQLite | Matplotlib",
    font=("Arial", 9),
    bg="#EAF2F8",
    fg="gray"
)

footer_label.pack(side="bottom", pady=15)


# START APPLICATION
root.mainloop()
