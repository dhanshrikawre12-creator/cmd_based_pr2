import tkinter as tk
from tkinter import messagebox
import csv
import os

FILE_NAME = "employees.csv"
FIELDS = ["Employee ID", "Name", "Department", "Salary"]

# Create CSV file if it does not exist
if not os.path.exists(FILE_NAME):
    file = open(FILE_NAME, "w", newline="")
    writer = csv.writer(file)
    writer.writerow(FIELDS)
    file.close()


# Add Employee
def add_employee():
    emp_id = entry_id.get()
    name = entry_name.get()
    department = entry_department.get()
    salary = entry_salary.get()

    if emp_id == "" or name == "" or department == "" or salary == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    file = open(FILE_NAME, "r", newline="")
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        if row[0] == emp_id:
            file.close()
            messagebox.showerror("Error", "Employee ID already exists")
            return

    file.close()

    file = open(FILE_NAME, "a", newline="")
    writer = csv.writer(file)
    writer.writerow([emp_id, name, department, salary])
    file.close()

    messagebox.showinfo("Success", "Employee Added Successfully")
    clear_fields()
    view_employee()


# View Employees
def view_employee():
    listbox.delete(0, tk.END)

    file = open(FILE_NAME, "r", newline="")
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        listbox.insert(tk.END, row)

    file.close()


# Clear Fields
def clear_fields():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_department.delete(0, tk.END)
    entry_salary.delete(0, tk.END)


# Select Employee
def select_employee(event):
    selected = listbox.curselection()

    if selected:
        data = listbox.get(selected[0])

        clear_fields()

        entry_id.insert(0, data[0])
        entry_name.insert(0, data[1])
        entry_department.insert(0, data[2])
        entry_salary.insert(0, data[3])


# Update Employee
def update_employee():
    emp_id = entry_id.get()

    if emp_id == "":
        messagebox.showwarning("Warning", "Enter Employee ID")
        return

    file = open(FILE_NAME, "r", newline="")
    reader = csv.reader(file)
    rows = list(reader)
    file.close()

    found = False

    for row in rows[1:]:
        if row[0] == emp_id:
            row[1] = entry_name.get()
            row[2] = entry_department.get()
            row[3] = entry_salary.get()
            found = True
            break

    if found:
        file = open(FILE_NAME, "w", newline="")
        writer = csv.writer(file)
        writer.writerows(rows)
        file.close()

        messagebox.showinfo("Success", "Employee Updated Successfully")
        clear_fields()
        view_employee()
    else:
        messagebox.showerror("Error", "Employee Not Found")


# Delete Employee
def delete_employee():
    emp_id = entry_id.get()

    if emp_id == "":
        messagebox.showwarning("Warning", "Enter Employee ID")
        return

    file = open(FILE_NAME, "r", newline="")
    reader = csv.reader(file)
    rows = list(reader)
    file.close()

    new_rows = [rows[0]]
    found = False

    for row in rows[1:]:
        if row[0] == emp_id:
            found = True
        else:
            new_rows.append(row)

    if found:
        file = open(FILE_NAME, "w", newline="")
        writer = csv.writer(file)
        writer.writerows(new_rows)
        file.close()

        messagebox.showinfo("Success", "Employee Deleted Successfully")
        clear_fields()
        view_employee()
    else:
        messagebox.showerror("Error", "Employee Not Found")


# Main Window
window = tk.Tk()
window.title("Employee Management System")
window.geometry("700x600")
window.configure(bg="lightblue")

# Heading
title = tk.Label(
    window,
    text="EMPLOYEE MANAGEMENT SYSTEM",
    font=("Arial", 10, "bold"),
    bg="black",
    fg="white"
)
title.pack(fill=tk.X, pady=10)

# Employee ID
tk.Label(window, text="Employee ID", font=("Arial", 12), bg="lightblue").pack()
entry_id = tk.Entry(window, font=("Arial", 12))
entry_id.pack(pady=5)

# Name
tk.Label(window, text="Name", font=("Arial", 12), bg="lightblue").pack()
entry_name = tk.Entry(window, font=("Arial", 12))
entry_name.pack(pady=5)

# Department
tk.Label(window, text="Department", font=("Arial", 12), bg="lightblue").pack()
entry_department = tk.Entry(window, font=("Arial", 12))
entry_department.pack(pady=5)

# Salary
tk.Label(window, text="Salary", font=("Arial", 12), bg="lightblue").pack()
entry_salary = tk.Entry(window, font=("Arial", 12))
entry_salary.pack(pady=5)

# Buttons
tk.Button(window, text="Add Employee", command=add_employee,
          bg="green", fg="white", width=15).pack(pady=5)

tk.Button(window, text="View Employees", command=view_employee,
          bg="blue", fg="white", width=15).pack(pady=5)

tk.Button(window, text="Update Employee", command=update_employee,
          bg="orange", fg="white", width=15).pack(pady=5)

tk.Button(window, text="Delete Employee", command=delete_employee,
          bg="red", fg="white", width=15).pack(pady=5)

tk.Button(window, text="Clear", command=clear_fields,
          width=15).pack(pady=5)

# Employee List
tk.Label(window, text="Employee Records",
         font=("Arial", 14, "bold"), bg="lightblue").pack(pady=5)

listbox = tk.Listbox(window, width=75, height=10)
listbox.pack(pady=5)
listbox.bind("<<ListboxSelect>>", select_employee)

window.mainloop()


