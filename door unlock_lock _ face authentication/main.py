
import tkinter as tk
from tkinter import ttk, LEFT, END
from PIL import Image, ImageTk

##############################################+=============================================================
root = tk.Tk()
root.configure(background="#2874a6")

w, h = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry("%dx%d+0+0" % (w, h))
root.title("Smart DeadBolt System using face verification")
#####For background Image
image2 = Image.open('face3.jpg')
image2 = image2.resize((w, h), Image.LANCZOS)

background_image = ImageTk.PhotoImage(image2)

background_label = tk.Label(root, image=background_image)

background_label.image = background_image

background_label.place(x=0, y=0)  # , relwidth=1, relheight=1)
#

label_l1 = tk.Label(root, text="Smart DeadBolt System using face verification",font=("Times New Roman", 35, 'bold'),
                    background="#152238", fg="white", width=60, height=2)
label_l1.place(x=0, y=0)


def reg():
    from subprocess import call
    call(["python","GUI_master.py"])

# def log():
#     from subprocess import call
#     call(["python","student_authentication.py"])
    
def window():
  root.destroy()


button1 = tk.Button(root, text="Face Authentication System", command=reg, width=20, height=1,font=('times', 20, ' bold '), bg="black", fg="white")
button1.place(x=200, y=200)

# button2 = tk.Button(root, text="User",command=log,width=14, height=1,font=('times', 20, ' bold '), bg="black", fg="white")
# button2.place(x=200, y=300)

button3 = tk.Button(root, text="Exit",command=window,width=14, height=1,font=('times', 20, ' bold '), bg="red", fg="white")
button3.place(x=200, y=400)
root.mainloop()