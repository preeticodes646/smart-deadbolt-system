import tkinter as tk
from tkinter import messagebox as ms
from datetime import datetime
import sqlite3
import cv2
import os
from tkinter import filedialog
from PIL import Image, ImageTk

root = tk.Tk()
root.configure(background="#31c9de")
root.geometry("1500x700")
root.title("Registration Form")
root.resizable(False, False)

# String variables for the form
Fulllname = tk.StringVar()
enrollment_no = tk.IntVar()
department = tk.StringVar()
exam_date = tk.StringVar()
exam_time = tk.IntVar()
password = tk.StringVar()
photo_path = ""  # To store the path of the uploaded photo
photos_dir = "student_photos"  # Folder to store photos

# Ensure the folder exists
os.makedirs(photos_dir, exist_ok=True)


def upload_photo():
    global photo_path
    filetypes = [("Image files", "*.jpg *.jpeg *.png")]
    selected_photo = filedialog.askopenfilename(title="Select a Photo", filetypes=filetypes)
    if selected_photo:
        ms.showinfo("Message", f"Photo uploaded successfully: {os.path.basename(selected_photo)}")
        photo_path = selected_photo
    else:
        ms.showwarning("Message", "No photo selected!")


def validate_exam_date(date):
    try:
        # Date should be in YYYY-MM-DD format
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_exam_time(time):
    if 0 <= time <= 24:
        return True
    return False


def insert():
    global photo_path
    fname = Fulllname.get()
    addr = enrollment_no.get()
    un = department.get()
    date = exam_date.get()
    time = exam_time.get()
    pwd = password.get()

    # Validate Exam Date and Exam Time
    if not validate_exam_date(date):
        ms.showinfo("Message", "Please enter a valid Exam Date (YYYY-MM-DD)")
        return
    if not validate_exam_time(time):
        ms.showinfo("Message", "Please enter a valid Exam Time (0-24 hours)")
        return

    # Validation for other fields
    if fname == "":
        ms.showinfo("Message", "Please enter Full Name")
        return
    if addr == "":
        ms.showinfo("Message", "Please enter Enrollment No")
        return
    if un == "":
        ms.showinfo("Message", "Please enter Department")
        return
    if not photo_path:
        ms.showinfo("Message", "Please upload a photo")
        return

    # Save the photo with the enrollment number as the filename
    saved_photo_path = os.path.join(photos_dir, f"{addr}.jpg")
    with open(photo_path, "rb") as file_in:
        with open(saved_photo_path, "wb") as file_out:
            file_out.write(file_in.read())

    # Insert the data into the database
    with sqlite3.connect('evaluation.db') as conn:
        cursor = conn.cursor()
        cursor.execute('CREATE TABLE IF NOT EXISTS registration (Fullname TEXT, enrollment_no INTEGER, department TEXT, exam_date TEXT, exam_time TEXT, photo_path TEXT, password TEXT)')
        cursor.execute('INSERT INTO registration (Fullname, enrollment_no, department, exam_date, exam_time, photo, password) VALUES (?, ?, ?, ?, ?, ?, ?)', (fname, addr, un, date, time, saved_photo_path, pwd))
        conn.commit()

    ms.showinfo('Success!', 'Account Created Successfully!')


def generate_hall_ticket():
    # Fetching data from the database
    with sqlite3.connect('evaluation.db') as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM registration WHERE enrollment_no=?", (enrollment_no.get(),))
        student = cursor.fetchone()

    if student:
        # Create a new window for the hall ticket
        hall_ticket_window = tk.Toplevel()
        hall_ticket_window.title("Hall Ticket")
        hall_ticket_window.geometry("500x600")

        # Display student's information
        tk.Label(hall_ticket_window, text="Hall Ticket", font=("Arial", 20, "bold"), fg="black").pack(pady=20)
        tk.Label(hall_ticket_window, text=f"Full Name: {student[1]}", font=("Arial", 14)).pack(pady=5)
        tk.Label(hall_ticket_window, text=f"Enrollment No: {student[3]}", font=("Arial", 14)).pack(pady=5)
        tk.Label(hall_ticket_window, text=f"Department: {student[4]}", font=("Arial", 14)).pack(pady=5)
        tk.Label(hall_ticket_window, text=f"Exam Date: {student[5]}", font=("Arial", 14)).pack(pady=5)
        tk.Label(hall_ticket_window, text=f"Exam Time: {student[6]}", font=("Arial", 14)).pack(pady=5)

        # Display the saved photo
        saved_photo_path = student[2]
        print(saved_photo_path)
        if os.path.exists(saved_photo_path):
            img = Image.open(saved_photo_path)
            img = img.resize((150, 150))  # Resize for display
            img = ImageTk.PhotoImage(img)

            photo_label = tk.Label(hall_ticket_window, image=img)
            photo_label.image = img  # Keep a reference to avoid garbage collection
            photo_label.pack(pady=10)
        else:
            tk.Label(hall_ticket_window, text="Photo not found!", font=("Arial", 14), fg="red").pack(pady=10)

        # Close button
        close_button = tk.Button(hall_ticket_window, text="Close", command=hall_ticket_window.destroy)
        close_button.pack(pady=20)
    else:
        ms.showinfo("Error", "No student found with this enrollment number.")


# UI Elements
l1 = tk.Label(root, text="Registration Form", font=("Times new roman", 20, "bold"), bg="black", fg="white")
l1.pack(fill="both")

# Full Name
l2 = tk.Label(root, text="Full Name :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
l2.place(x=50, y=100)
t1 = tk.Entry(root, textvar=Fulllname, width=20, font=('', 15))
t1.place(x=300, y=100)

# Enrollment No
l3 = tk.Label(root, text="Enrollment No :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
l3.place(x=50, y=150)
t2 = tk.Entry(root, textvar=enrollment_no, width=20, font=('', 15))
t2.place(x=300, y=150)

# Department
l4 = tk.Label(root, text="Department :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
l4.place(x=50, y=200)
t3 = tk.Entry(root, textvar=department, width=20, font=('', 15))
t3.place(x=300, y=200)

# Exam Date
l5 = tk.Label(root, text="Exam Date (YYYY-MM-DD) :", width=20, font=("Times new roman", 15, "bold"), bg="snow")
l5.place(x=50, y=250)
t4 = tk.Entry(root, textvar=exam_date, width=20, font=('', 15))
t4.place(x=300, y=250)

# Exam Time
l6 = tk.Label(root, text="Exam Time (0-24 hours) :", width=18, font=("Times new roman", 15, "bold"), bg="snow")
l6.place(x=50, y=300)
t5 = tk.Entry(root, textvar=exam_time, width=20, font=('', 15))
t5.place(x=300, y=300)

# Password
l9 = tk.Label(root, text="Password:", width=12, font=("Arial", 14), bg="lightgray")
l9.place(x=50, y=350)
t9 = tk.Entry(root, textvar=password, width=20, font=("Arial", 14), show="*")
t9.place(x=300, y=350)

# Photo Upload Button
btn_upload_photo = tk.Button(root, text="Upload Photo", bg="blue", font=("", 15), fg="white", width=14, height=1, command=upload_photo)
btn_upload_photo.place(x=400, y=450)

# Register Button
btn_register = tk.Button(root, text="Register", bg="red", font=("", 15), fg="white", width=9, height=1, command=insert)
btn_register.place(x=250, y=550)

# Generate Hall Ticket Button
btn_generate_hall_ticket = tk.Button(root, text="Generate Hall Ticket", bg="green", font=("", 15), fg="white", width=18, height=1, command=generate_hall_ticket)
btn_generate_hall_ticket.place(x=400, y=550)

root.mainloop()
