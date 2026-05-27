from tkinter import * 
import tkinter as tk
from tkinter import ttk, LEFT, END
import time
import numpy as np
import cv2
import os
from PIL import Image , ImageTk     
from PIL import Image 
#import pandas as pd
import openpyxl
from tkinter import messagebox as ms
import smtplib
from email.message import EmailMessage
root = tk.Tk()
root.configure(background="#2874a6")
#root.geometry("1300x700")
import sqlite3
my_conn = sqlite3.connect('face.db')

w, h = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry("%dx%d+0+0" % (w, h))
root.title("Smart DeadBolt System")


#++++++++++++++++++++++++++++++++++++++++++++
root.geometry("1800x900") 
#####For background Image
image2 =Image.open('face1.jpeg')
image2 =image2.resize((w,h), Image.LANCZOS )

background_image=ImageTk.PhotoImage(image2)

background_label = tk.Label(root, image=background_image)

background_label.image = background_image

background_label.place(x=0, y=0) 


label_l1 = tk.Label(root, text="Smart DeadBolt System using face verification",font=("Times New Roman",20, 'bold'),
                    background="gray",borderwidth=5,relief='solid', fg="black",padx=300,pady=40)
label_l1.place(x=300, y=0)

frame_alpr = tk.LabelFrame(root, text=" --Process-- ", width=280, height=500, bd=5, font=('times', 15, ' bold '),bg="seashell4")
frame_alpr.grid(row=0, column=0, sticky='nw')
frame_alpr.place(x=5, y=100)


def Create_database():
        
    face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
    
    cap = cv2.VideoCapture(0)
    
#    id = input('enter user id')
    id=entry2.get()
    
    sampleN=0;
    
    while 1:
    
        ret, img = cap.read()
    
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    
        for (x,y,w,h) in faces:
    
            sampleN=sampleN+1;
    
            cv2.imwrite("facesData/User."+str(id)+ "." +str(sampleN)+ ".jpg", gray[y:y+h, x:x+w])
    
            cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)
    
            cv2.waitKey(100)
    
        cv2.imshow('img',img)
    
        cv2.waitKey(1)
    
        if sampleN > 40:
    
            break
    
    cap.release()
    entry2.delete(0,'end')
    cv2.destroyAllWindows()
def mail():
    print("Mail Sending")
    from subprocess import call
    call(["python", "mail.py"])
def update_label(str_T):
    #clear_img()
    result_label = tk.Label(root, text=str_T, width=40, font=("bold", 25), bg='bisque2', fg='black')
    result_label.place(x=300, y=400)

def Train_database():
           
    recognizer =cv2.face.LBPHFaceRecognizer_create();
    
    path="facesData"
    
    def getImagesWithID(path):
    
        imagePaths = [os.path.join(path, f) for f in os.listdir(path)]   
    
     # print image_path   
    
     #getImagesWithID(path)
    
        faces = []
    
        IDs = []
    
        for imagePath in imagePaths:      
    
      # Read the image and convert to grayscale
    
            facesImg = Image.open(imagePath).convert('L')
    
            faceNP = np.array(facesImg, 'uint8')
    
            # Get the label of the image
            
    
            ID= int(os.path.split(imagePath)[-1].split(".")[1])
    
             # Detect the face in the image
    
            faces.append(faceNP)
    
            IDs.append(ID)
    
            cv2.imshow("Adding faces for traning",faceNP)
    
            cv2.waitKey(10)
    
        return np.array(IDs), faces
    
    Ids,faces  = getImagesWithID(path)
    
    recognizer.train(faces,Ids)
    
    recognizer.save("trainingdata.yml")
    
    cv2.destroyAllWindows()

def Test_database():
 
      flag = 0
      recognizer = cv2.face.LBPHFaceRecognizer_create(1, 8, 8, 8, 100)
      recognizer.read('trainingdata.yml')
      cascadePath = "haarcascade_frontalface_default.xml"
      faceCascade = cv2.CascadeClassifier(cascadePath)
      font = cv2.FONT_HERSHEY_SIMPLEX

      #names = ['None', 'Authenticated Person']  # Replace with actual names if needed

      # Start video capture
      cam = cv2.VideoCapture(0)
      cam.set(3, 640)
      cam.set(4, 480)

      minW = 0.1 * cam.get(3)
      minH = 0.1 * cam.get(4)

      while True:
          ret, img = cam.read()
          gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
          faces = faceCascade.detectMultiScale(gray, 1.3, 8, minSize=(int(minW), int(minH)))

          for (x, y, w, h) in faces:
              cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
              id, confidence = recognizer.predict(gray[y:y + h, x:x + w])

              if confidence < 60:
#                  name = names[id]
                  confidence_text = "  {0}%".format(round(100 - confidence))

                  cv2.putText(img, str(confidence_text), (x + 5, y + h - 5), font, 1, (255, 255, 0), 1)
                  # Retrieve data from the database
                  with sqlite3.connect('evaluation.db') as conn:
                      cursor = conn.cursor()
                      cursor.execute("SELECT * FROM admin_registration WHERE id=?", (id,))
                      person_data = cursor.fetchone()
                      if person_data:
                          print("Full Name:", person_data[1])
                  cv2.putText(img, str(person_data[1]), (x + 5, y - 5), font, 1, (255, 255, 255), 2)



                  if person_data:
                    ms.showinfo("Message", "Person authenticated successfully!")
                    #ms.showinfo("Door unlocked. You may proceed..!")
                    update_label('Door unlocked. You may proceed..')
                    cam.release()
                    
                    
                    
                   
              else:
                  id = "Unknown Person"
                  confidence_text = "  {0}%".format(round(100 - confidence))
                  cv2.imwrite('abc.png',img)
                  cv2.putText(img, str(id), (x + 5, y - 5), font, 1, (255, 255, 255), 2)
                  cv2.putText(img, str(confidence_text), (x + 5, y + h - 5), font, 1, (255, 255, 0), 1)
                  mail()
                  ms.showinfo("mail send successfully!")
                  
                  cv2.imshow('Camera Feed', img)
                  update_label('Door locked. You may proceed..')
                  cam.release()

          cv2.imshow('Camera Feed', img)
          # cam.release()
          # cv2.destroyAllWindows()
          
def mail():
    import smtplib
    from email.message import EmailMessage
    import imghdr

    Sender_Email = "mohanr2416@gmail.com"
    Reciever_Email = "mohanr2416@gmail.com"

    Password ='vmmq jfqj ezfv hkey'
    newMessage = EmailMessage()    #creating an object of EmailMessage class
    newMessage['Subject'] = "Unauthenticated person" #Defining email subject
    newMessage['From'] = Sender_Email  #Defining sender email
    newMessage['To'] = Reciever_Email  #Defining reciever email


    import requests
    import json
    
    # send_url = "http://api.ipstack.com/check?access_key=f0aa3d883536c94977cb4060e2fc4ffb"
    # geo_req = requests.get(send_url)
    # geo_json = json.loads(geo_req.text)
    # latitude = geo_json['latitude']
    # longitude = geo_json['longitude']
    # city = geo_json['city']
    # print(latitude,' ----------',longitude,city)

    #newMessage.set_content('Hi,Vehical theft Detected Unkonwn person detect ... \n Here attached location: \n Latitude is:'+str(latitude)+'\n Langitude is:'+str(longitude)) #Defining email body
    with open('abc.png', 'rb') as f:
        image_data = f.read()
        image_type = imghdr.what(f.name)
        image_name = f.name
    newMessage.add_attachment(image_data, maintype='image', subtype=image_type, filename=image_name)
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        
        smtp.login(Sender_Email, Password)              
        smtp.send_message(newMessage) 

def registration():
    
##### tkinter window ######
    
    print("Registration")
    from subprocess import call
    call(["python", "registration.py"]) 


def display():
    
##### tkinter window ######
    
    print("Display")
    from subprocess import call
    call(["python", "display.py"]) 



        
def ID():     
    my_conn = sqlite3.connect('evaluation.db')
    r_set=my_conn.execute("SELECT * FROM admin_registration")
    i=0 # row value inside the loop 
    for student in r_set: 
        for j in range(len(student)):
            e =tk.Entry(frame_display, width=10, fg='blue') 
            e.grid(row=i, column=j) 
            e.insert(END, student[j])
        i=i+1
        
def reg():
    from subprocess import call
    call(["python","registration.py"])
    
def data():
    from subprocess import call
    call(["python","display.py"])
    


def window():
    root.destroy()


button1 = tk.Button(frame_alpr, text="Registration", command=reg,width=20, height=1, font=('times', 15, ' bold '),bg="purple",fg="white")
button1.place(x=10, y=40)

button1 = tk.Button(frame_alpr, text="Create Face Data", command=Create_database,width=15, height=1, font=('times', 15, ' bold '),bg="purple",fg="white")
button1.place(x=10, y=100)

button2 = tk.Button(frame_alpr, text="Train Face Data", command=Train_database, width=20, height=1, font=('times', 15, ' bold '),bg="purple",fg="white")
button2.place(x=10, y=160)


button3 = tk.Button(frame_alpr, text="Data Display", command=data, width=20, height=1, font=('times', 15, ' bold '),bg="purple",fg="white")
button3.place(x=12, y=220)


entry2=tk.Entry(frame_alpr,bd=2,width=7)
entry2.place(x=210, y=110)

button3 = tk.Button(root, text="Face Verification", command=Test_database, width=20, height=1, font=('times', 15, ' bold '),bg="purple",fg="white")
button3.place(x=10, y=410)

exit = tk.Button(frame_alpr, text="Exit", command=window, width=20, height=1, font=('times', 15, ' bold '),bg="red",fg="white")
exit.place(x=10, y=340)



root.mainloop()